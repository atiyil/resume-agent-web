# 🎬 Demo Script - AI Resume Screening Agent

## 2-Minute Demo Walkthrough

Use this script to present your AI agent demo effectively!

---

## 🎯 Demo Goal
Show how an autonomous AI agent can:
1. Monitor for new resumes autonomously
2. Make goal-driven decisions
3. Plan its own actions
4. Work continuously without human intervention

---

## 📋 Pre-Demo Checklist

- [ ] `.env` file configured with Perplexity API key
- [ ] Dependencies installed (`pip3 install -r requirements.txt`)
- [ ] 3-5 sample PDF resumes ready (in a separate folder, NOT in ./resumes/)
- [ ] Terminal window prepared
- [ ] Browser ready to open http://localhost:8000

---

## 🎤 Demo Script

### Part 1: Introduction (15 seconds)

**SAY:**
> "I built an autonomous AI agent that screens resumes without any human intervention. Let me show you how it works."

**DO:**
- Show the project folder structure briefly
- Highlight key files: `agent.py`, `monitor.py`, `main.py`

---

### Part 2: Start the Agent (20 seconds)

**SAY:**
> "I'll start the agent. Notice it has a clear goal: Find 3 qualified candidates with a score of 75 or higher."

**DO:**
```bash
cd /Users/ati/dev/resume-agent
python3 main.py
```

**SHOW:**
- Terminal output showing the goal
- Monitoring message
- Current progress: 0/3

**SAY:**
> "The agent is now running autonomously, monitoring the resumes folder 24/7."

---

### Part 3: Open Dashboard (10 seconds)

**DO:**
- Open browser to http://localhost:8000

**SHOW:**
- Clean, modern dashboard
- Goal progress bar at 0%
- Empty state: "No resumes processed yet"

**SAY:**
> "Here's the real-time dashboard. Now watch what happens when I add resumes."

---

### Part 4: The Magic - Drop Resumes (60 seconds)

**SAY:**
> "I'm going to drop 5 resumes into the monitored folder. The agent will autonomously detect, analyze, and decide on each one."

**DO:**
- Copy 3-5 PDF resumes into `./resumes/` folder
- Switch between terminal and browser to show both

**POINT OUT (in terminal):**
```
🤖 Agent processing: john_doe.pdf
🧠 Agent planning next action...
   Decision: score_resume - Evaluating candidate to reach goal
📊 Scoring resume...
   Score: 82/100 - ✅ ACCEPTED
   Progress: 1/3 qualified candidates
```

**POINT OUT (in dashboard):**
- Progress bar filling up in real-time
- Resume cards appearing with scores
- Agent's reasoning displayed: "Evaluating candidate to reach goal"
- Detailed breakdowns: skills (32/40), experience (25/30), etc.
- Strengths and weaknesses listed

**SAY:**
> "Notice the agent is making its own decisions. It's planning each action based on the current state and its goal."

---

### Part 5: Goal Achievement (15 seconds)

**WAIT FOR:**
Agent to reach 3 qualified candidates

**POINT OUT:**
```
🎉 GOAL ACHIEVED! Found 3 qualified candidates!
```

**SAY:**
> "The agent achieved its goal! If I drop more resumes now, it will skip them because the goal is met. This is true goal-driven behavior."

**DO (optional):**
- Drop another resume to show it gets skipped
- Show terminal message: "Goal already achieved"

---

### Part 6: Show Agent Capabilities (20 seconds)

**POINT OUT on dashboard:**

1. **Autonomy:**
   - "No manual upload button needed"
   - "Agent detected files automatically"

2. **Planning:**
   - Click on "Agent's Reasoning" section
   - "See how the LLM plans each action"

3. **Goal-Driven:**
   - "Progress: 3/3 - Goal achieved"
   - "Agent knows when to stop"

4. **Continuous:**
   - "Would run 24/7 if left running"

---

### Part 7: Reset Demo (10 seconds - Optional)

**SAY:**
> "I can reset the agent to demo again."

**DO:**
- Click "Reset Agent" button
- Show everything cleared
- Progress back to 0/3

---

## 🎯 Key Talking Points

Emphasize these throughout:

### ✅ **Autonomous Triggering**
- "No manual uploads"
- "Agent monitors folder automatically"
- "Detects and processes without human intervention"

### ✅ **Goal-Driven Behavior**
- "Clear objective: Find 3 qualified candidates"
- "Tracks progress autonomously"
- "Stops when goal is achieved"

### ✅ **Multi-Step Planning**
- "LLM decides: should I score this? Skip it? Am I done?"
- "Plans based on current state"
- "Not just a simple API call"

### ✅ **Continuous Operation**
- "Could run 24/7"
- "Monitors in real-time"
- "Always ready for new resumes"

---

## 💡 Bonus Points to Mention

- **Perplexity API**: "Using Perplexity's LLM for reasoning"
- **Real-time UI**: "Server-Sent Events for live updates"
- **Persistence**: "State saved to disk, survives restarts"
- **Extensible**: "Easy to add more features like email notifications, LinkedIn search, etc."

---

## 🔥 Wow Factor Moments

1. **Live processing animation** - Watch spinner appear as agent works
2. **Agent reasoning** - Show the yellow "Agent's Reasoning" box
3. **Goal achievement notification** - The 🎉 moment
4. **Progress bar filling** - Visual satisfaction

---

## ❓ Anticipated Questions & Answers

**Q: "Is this using OpenAI?"**
A: "No, it's using Perplexity AI, which provides reasoning and web-connected LLM capabilities."

**Q: "Can it handle different job types?"**
A: "Yes! You can customize the scoring criteria in the agent prompt for any role."

**Q: "What about email integration?"**
A: "Great idea! The architecture supports it - you'd add an email monitor alongside the file watcher."

**Q: "Does it learn from feedback?"**
A: "This demo shows the core agent capabilities. Learning could be added by tracking hiring outcomes."

**Q: "How fast is it?"**
A: "About 5-10 seconds per resume, depending on API response time."

---

## 🎬 Alternative: 30-Second Speed Demo

If you only have 30 seconds:

1. **Start agent** (already running)
2. **Show dashboard** at 0/3
3. **Drop 5 resumes** at once
4. **Watch live processing** - point to real-time updates
5. **Show goal achieved** - 3/3!

**One sentence:**
> "This autonomous AI agent monitors a folder, scores resumes, and works toward a goal—all without any manual intervention."

---

## 📊 Success Metrics

Your demo was successful if the audience understands:

- ✅ It's **autonomous** (no manual triggering)
- ✅ It's **goal-driven** (has objectives, tracks progress)
- ✅ It **plans** (LLM makes decisions, not just scores)
- ✅ It's **continuous** (could run forever)

These are the key differentiators of a true AI agent vs. a simple API wrapper!

---

**Break a leg! 🎭**
