import time
import asyncio
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from agent import ResumeAgent
import os
from dotenv import load_dotenv

load_dotenv()


class ResumeHandler(FileSystemEventHandler):
    def __init__(self, agent: ResumeAgent, callback=None):
        self.agent = agent
        self.callback = callback
        self.processing = set()
    
    def on_created(self, event):
        if event.is_directory:
            return
        
        file_path = Path(event.src_path)
        
        # Only process PDF files
        if file_path.suffix.lower() != '.pdf':
            return
        
        # Avoid processing the same file multiple times
        if str(file_path) in self.processing:
            return
        
        self.processing.add(str(file_path))
        
        # Give file time to finish writing
        time.sleep(1)
        
        print(f"\n🔔 New resume detected: {file_path.name}")
        
        try:
            result = self.agent.process_resume(str(file_path))
            
            # Call callback if provided (for web updates)
            if self.callback:
                asyncio.run(self.callback(result))
        except Exception as e:
            print(f"❌ Error processing {file_path.name}: {str(e)}")
        finally:
            self.processing.discard(str(file_path))


class ResumeMonitor:
    def __init__(self, watch_dir: str, agent: ResumeAgent, callback=None):
        self.watch_dir = Path(watch_dir)
        self.watch_dir.mkdir(exist_ok=True)
        self.agent = agent
        self.callback = callback
        self.observer = None
    
    def start(self):
        """Start monitoring the directory"""
        event_handler = ResumeHandler(self.agent, self.callback)
        self.observer = Observer()
        self.observer.schedule(event_handler, str(self.watch_dir), recursive=False)
        self.observer.start()
        print(f"👁️  Monitoring {self.watch_dir} for new resumes...")
        print(f"🎯 Goal: Find {self.agent.goal_count} candidates with score >= {self.agent.min_score}")
        print(f"📊 Current progress: {self.agent.state['qualified_candidates']}/{self.agent.goal_count}\n")
    
    def stop(self):
        """Stop monitoring"""
        if self.observer:
            self.observer.stop()
            self.observer.join()
    
    def process_existing_files(self):
        """Process any existing PDF files in the directory"""
        pdf_files = list(self.watch_dir.glob("*.pdf"))
        
        if not pdf_files:
            print("📁 No existing PDFs found in watch directory")
            return
        
        print(f"📁 Found {len(pdf_files)} existing PDF(s), processing...")
        
        for pdf_file in pdf_files:
            if self.agent.state.get("goal_achieved"):
                print("\n🎉 Goal already achieved, stopping processing")
                break
            
            try:
                result = self.agent.process_resume(str(pdf_file))
                
                # Call callback if provided
                if self.callback:
                    asyncio.run(self.callback(result))
            except Exception as e:
                print(f"❌ Error processing {pdf_file.name}: {str(e)}")


if __name__ == "__main__":
    # For standalone testing
    api_key = os.getenv("PERPLEXITY_API_KEY")
    if not api_key:
        print("❌ PERPLEXITY_API_KEY not found in environment")
        exit(1)
    
    goal_count = int(os.getenv("GOAL_QUALIFIED_COUNT", 3))
    min_score = int(os.getenv("GOAL_MIN_SCORE", 75))
    
    agent = ResumeAgent(api_key, goal_count, min_score)
    monitor = ResumeMonitor("resumes", agent)
    
    # Process existing files first
    monitor.process_existing_files()
    
    # Start monitoring
    monitor.start()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n👋 Stopping monitor...")
        monitor.stop()
