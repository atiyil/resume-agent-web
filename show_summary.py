#!/usr/bin/env python3
"""Display summary of processed resumes"""
import json
from pathlib import Path

def show_summary():
    state_file = Path("data/agent_state.json")
    results_file = Path("data/results.json")
    
    if not state_file.exists() or not results_file.exists():
        print("No results found. Run the agent first!")
        return
    
    with open(state_file) as f:
        state = json.load(f)
    
    with open(results_file) as f:
        results = json.load(f)
    
    min_score = 75  # From env
    goal_count = 3
    
    print("\n" + "="*70)
    print("📊 PROCESSING COMPLETE - RESULTS SUMMARY")
    print("="*70)
    print(f"\nGoal: Find {goal_count} qualified candidates (score >= {min_score})")
    
    if state['goal_achieved']:
        print(f"Status: ✅ GOAL ACHIEVED")
    else:
        print(f"Status: ⏳ IN PROGRESS ({state['qualified_candidates']}/{goal_count})")
    
    print(f"\nTotal Processed: {state['total_processed']} resumes")
    print(f"Qualified: {state['qualified_candidates']}")
    print(f"Rejected: {state['total_processed'] - state['qualified_candidates']}")
    if state['total_processed'] > 0:
        print(f"Acceptance Rate: {int((state['qualified_candidates'] / state['total_processed']) * 100)}%")
    
    print("\n" + "-"*70)
    print("INDIVIDUAL RESULTS:")
    print("-"*70)
    
    for i, result in enumerate(results, 1):
        score = result.get('overall_score', 0)
        filename = result.get('filename', 'Unknown')
        decision = "✅ ACCEPTED" if score >= min_score else "❌ REJECTED"
        
        print(f"\n{i}. {filename}")
        print(f"   Score: {score}/100 - {decision}")
        
        if 'category_scores' in result:
            cat = result['category_scores']
            print(f"   Breakdown: Skills({cat.get('technical_skills',0)}/40) | "
                  f"Experience({cat.get('work_experience',0)}/30) | "
                  f"Education({cat.get('education',0)}/15) | "
                  f"Progression({cat.get('career_progression',0)}/15)")
        
        if 'summary' in result:
            summary = result['summary']
            if len(summary) > 100:
                summary = summary[:97] + "..."
            print(f"   Summary: {summary}")
    
    print("\n" + "="*70)
    if state['goal_achieved']:
        print(f"🎉 Top {goal_count} Qualified Candidates Found!")
    else:
        print(f"⏳ Still processing... {state['qualified_candidates']}/{goal_count} found")
    print("="*70 + "\n")

if __name__ == "__main__":
    show_summary()
