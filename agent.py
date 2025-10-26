import os
import json
import time
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime
from openai import OpenAI
import pypdf


class ResumeAgent:
    def __init__(self, api_key: str, goal_count: int = 3, min_score: int = 75, job_description_path: str = "job_description.txt"):
        # Perplexity uses OpenAI-compatible API
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.perplexity.ai"
        )
        self.goal_count = goal_count
        self.min_score = min_score
        self.results_file = Path("data/results.json")
        self.state_file = Path("data/agent_state.json")
        self.results_file.parent.mkdir(exist_ok=True)
        
        # Load job description
        self.job_description = self._load_job_description(job_description_path)
        
        # Initialize or load state
        self.state = self._load_state()
    
    def _load_job_description(self, job_desc_path: str) -> str:
        """Load job description from file"""
        try:
            with open(job_desc_path, 'r') as f:
                return f.read().strip()
        except FileNotFoundError:
            return "General Software Engineer position requiring strong technical skills and experience."
    
    def _load_state(self) -> Dict:
        """Load agent state from disk"""
        if self.state_file.exists():
            with open(self.state_file, 'r') as f:
                return json.load(f)
        return {
            "qualified_candidates": 0,
            "total_processed": 0,
            "goal_achieved": False,
            "processed_files": []
        }
    
    def _save_state(self):
        """Save agent state to disk"""
        with open(self.state_file, 'w') as f:
            json.dump(self.state, f, indent=2)
    
    def _load_results(self) -> List[Dict]:
        """Load previous results"""
        if self.results_file.exists():
            with open(self.results_file, 'r') as f:
                return json.load(f)
        return []
    
    def _save_result(self, result: Dict):
        """Save a new result"""
        results = self._load_results()
        results.append(result)
        with open(self.results_file, 'w') as f:
            json.dump(results, f, indent=2)
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract text content from PDF"""
        try:
            reader = pypdf.PdfReader(pdf_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text.strip()
        except Exception as e:
            return f"Error extracting PDF: {str(e)}"
    
    def plan_next_action(self, resume_text: str, filename: str) -> Dict:
        """Agent decides what to do with this resume"""
        prompt = f"""You are an autonomous hiring agent. Your goal: Find {self.goal_count} qualified candidates (score >= {self.min_score}).

Current status:
- Qualified candidates found: {self.state['qualified_candidates']}/{self.goal_count}
- Total processed: {self.state['total_processed']}
- Goal achieved: {self.state['goal_achieved']}

New resume to evaluate: {filename}

Resume content (first 1000 chars):
{resume_text[:1000]}...

Decide your next action. Respond in JSON format:
{{
    "action": "score_resume" or "skip" or "goal_achieved",
    "reasoning": "brief explanation of your decision"
}}

If goal is already achieved, return "goal_achieved". Otherwise, return "score_resume"."""

        try:
            response = self.client.chat.completions.create(
                model="sonar",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2
            )
            
            content = response.choices[0].message.content
            # Extract JSON from response
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                content = content.split("```")[1].split("```")[0].strip()
            
            return json.loads(content)
        except Exception as e:
            return {
                "action": "score_resume",
                "reasoning": f"Error in planning: {str(e)}, defaulting to score"
            }
    
    def score_resume(self, resume_text: str, filename: str) -> Dict:
        """Score the resume using Perplexity LLM"""
        prompt = f"""You are an expert technical recruiter. Score this resume on a scale of 0-100 based on how well it matches the job description.

Job Description:
{self.job_description}

---

Evaluate the resume based on:
1. Technical skills match (40 points) - How well do their skills align with requirements?
2. Work experience quality (30 points) - Relevant experience and achievements
3. Education background (15 points) - Academic qualifications
4. Career progression (15 points) - Growth trajectory and leadership

Resume:
{resume_text}

Respond in JSON format:
{{
    "overall_score": <number 0-100>,
    "category_scores": {{
        "technical_skills": <0-40>,
        "work_experience": <0-30>,
        "education": <0-15>,
        "career_progression": <0-15>
    }},
    "strengths": ["strength 1", "strength 2", "strength 3"],
    "weaknesses": ["weakness 1", "weakness 2"],
    "recommendation": "accept" or "reject",
    "summary": "brief 1-sentence summary of candidate fit"
}}"""

        try:
            response = self.client.chat.completions.create(
                model="sonar",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            
            content = response.choices[0].message.content
            # Extract JSON from response
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                content = content.split("```")[1].split("```")[0].strip()
            
            score_data = json.loads(content)
            score_data["filename"] = filename
            score_data["timestamp"] = datetime.now().isoformat()
            
            return score_data
        except Exception as e:
            return {
                "filename": filename,
                "overall_score": 0,
                "error": str(e),
                "recommendation": "reject",
                "timestamp": datetime.now().isoformat()
            }
    
    def process_resume(self, pdf_path: str) -> Dict:
        """Main processing pipeline for a resume"""
        filename = Path(pdf_path).name
        
        # Check if already processed
        if filename in self.state["processed_files"]:
            return {
                "status": "skipped",
                "reason": "Already processed",
                "filename": filename
            }
        
        # Check if goal already achieved
        if self.state["goal_achieved"]:
            return {
                "status": "skipped",
                "reason": "Goal already achieved",
                "filename": filename
            }
        
        # Extract text
        resume_text = self.extract_text_from_pdf(pdf_path)
        
        if not resume_text or "Error" in resume_text:
            return {
                "status": "error",
                "error": resume_text,
                "filename": filename
            }
        
        # Agent plans next action
        plan = self.plan_next_action(resume_text, filename)
        
        if plan["action"] == "goal_achieved":
            self.state["goal_achieved"] = True
            self._save_state()
            return {
                "status": "goal_achieved",
                "filename": filename,
                "plan": plan
            }
        
        if plan["action"] == "skip":
            self.state["processed_files"].append(filename)
            self._save_state()
            return {
                "status": "skipped",
                "filename": filename,
                "plan": plan
            }
        
        # Score the resume
        score_result = self.score_resume(resume_text, filename)
        
        # Update state
        self.state["total_processed"] += 1
        self.state["processed_files"].append(filename)
        
        if score_result["overall_score"] >= self.min_score:
            self.state["qualified_candidates"] += 1
            decision = "✅ ACCEPTED"
        else:
            decision = "❌ REJECTED"
        
        # Check if goal achieved
        if self.state["qualified_candidates"] >= self.goal_count:
            self.state["goal_achieved"] = True
        
        self._save_state()
        
        # Add planning context to result
        score_result["agent_decision"] = plan
        score_result["decision"] = decision
        score_result["state_snapshot"] = {
            "qualified_count": self.state["qualified_candidates"],
            "goal": self.goal_count,
            "goal_achieved": self.state["goal_achieved"]
        }
        
        # Save result
        self._save_result(score_result)
        
        return {
            "status": "completed",
            "result": score_result
        }
    
    def get_current_state(self) -> Dict:
        """Get current agent state"""
        return {
            **self.state,
            "goal_count": self.goal_count,
            "min_score": self.min_score
        }
    
    def get_all_results(self) -> List[Dict]:
        """Get all scored resumes"""
        return self._load_results()
    
    def _print_summary(self):
        """Print a summary of all processed resumes"""
        results = self._load_results()
        
        print("\n" + "="*70)
        print("📊 PROCESSING COMPLETE - RESULTS SUMMARY")
        print("="*70)
        print(f"\nGoal: Find {self.goal_count} qualified candidates (score >= {self.min_score})")
        print(f"Status: ✅ GOAL ACHIEVED")
        print(f"\nTotal Processed: {self.state['total_processed']} resumes")
        print(f"Qualified: {self.state['qualified_candidates']}")
        print(f"Rejected: {self.state['total_processed'] - self.state['qualified_candidates']}")
        print(f"Acceptance Rate: {int((self.state['qualified_candidates'] / self.state['total_processed']) * 100)}%")
        print("\n" + "-"*70)
        print("INDIVIDUAL RESULTS:")
        print("-"*70)
        
        for i, result in enumerate(results, 1):
            score = result.get('overall_score', 0)
            filename = result.get('filename', 'Unknown')
            decision = "✅ ACCEPTED" if score >= self.min_score else "❌ REJECTED"
            
            print(f"\n{i}. {filename}")
            print(f"   Score: {score}/100 - {decision}")
            
            if 'category_scores' in result:
                cat = result['category_scores']
                print(f"   Breakdown: Skills({cat.get('technical_skills',0)}/40) | "
                      f"Experience({cat.get('work_experience',0)}/30) | "
                      f"Education({cat.get('education',0)}/15) | "
                      f"Progression({cat.get('career_progression',0)}/15)")
            
            if 'summary' in result:
                print(f"   Summary: {result['summary']}")
        
        print("\n" + "="*70)
        print(f"🎉 Top {self.goal_count} Qualified Candidates Found!")
        print("="*70 + "\n")
