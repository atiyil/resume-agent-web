"""
Demo controller for web-based resume screening demo
Simulates automatic resume processing with random delays
"""
import asyncio
import random
from pathlib import Path
from typing import Callable, Optional
from agent import ResumeAgent


class DemoController:
    def __init__(self, agent: ResumeAgent, sample_dir: str = "sample_resumes"):
        self.agent = agent
        self.sample_dir = Path(sample_dir)
        self.is_running = False
        self.is_paused = False
        self.current_file = None
        
    async def run_demo(self, progress_callback: Optional[Callable] = None):
        """Run automated demo by processing resumes one by one"""
        if self.is_running:
            return {"status": "already_running"}
        
        self.is_running = True
        
        # Get all sample resumes
        resume_files = list(self.sample_dir.glob("*.pdf"))
        random.shuffle(resume_files)  # Process in random order
        
        if progress_callback:
            await progress_callback({
                "type": "demo_started",
                "data": {
                    "total_resumes": len(resume_files)
                }
            })
        
        for resume_path in resume_files:
            if not self.is_running:
                break
            
            # Wait while paused
            while self.is_paused and self.is_running:
                await asyncio.sleep(0.5)
            
            if not self.is_running:
                break
            
            # Check if goal already achieved
            if self.agent.state.get("goal_achieved"):
                if progress_callback:
                    await progress_callback({
                        "type": "goal_achieved",
                        "data": {
                            "message": "Goal achieved! Demo complete."
                        }
                    })
                break
            
            self.current_file = resume_path.name
            
            # Notify processing started
            if progress_callback:
                await progress_callback({
                    "type": "processing_started",
                    "data": {
                        "filename": resume_path.name
                    }
                })
            
            # Simulate thinking/processing time
            await asyncio.sleep(random.uniform(1.5, 3.0))
            
            # Process the resume
            try:
                result = self.agent.process_resume(str(resume_path))
                
                if progress_callback:
                    await progress_callback({
                        "type": "processing_complete",
                        "data": {
                            "filename": resume_path.name,
                            "result": result
                        }
                    })
                
                # Delay before next resume
                await asyncio.sleep(random.uniform(1.0, 2.0))
                
            except Exception as e:
                if progress_callback:
                    await progress_callback({
                        "type": "error",
                        "data": {
                            "filename": resume_path.name,
                            "error": str(e)
                        }
                    })
        
        self.is_running = False
        self.current_file = None
        
        if progress_callback:
            await progress_callback({
                "type": "demo_complete",
                "data": {
                    "final_state": self.agent.get_current_state(),
                    "results": self.agent.get_all_results()
                }
            })
        
        return {"status": "completed"}
    
    def stop_demo(self):
        """Stop the demo"""
        self.is_running = False
        self.is_paused = False
        return {"status": "stopped"}
    
    def pause_demo(self):
        """Pause the demo"""
        self.is_paused = True
        return {"status": "paused"}
    
    def resume_demo(self):
        """Resume the demo"""
        self.is_paused = False
        return {"status": "resumed"}
    
    def get_status(self):
        """Get current demo status"""
        return {
            "is_running": self.is_running,
            "is_paused": self.is_paused,
            "current_file": self.current_file,
            "agent_state": self.agent.get_current_state()
        }
    
    def reset_demo(self):
        """Reset demo state"""
        self.stop_demo()
        # Reset agent state
        self.agent.state = {
            "qualified_candidates": 0,
            "total_processed": 0,
            "goal_achieved": False,
            "processed_files": []
        }
        self.agent._save_state()
        
        # Clear results
        if self.agent.results_file.exists():
            self.agent.results_file.unlink()
        
        return {"status": "reset"}
