# 🚀 Setup Guide - AI Resume Screening Agent

Follow these steps to get your agent running in 5 minutes!

## Prerequisites

- Python 3.8+ installed
- Perplexity API key ([Get one here](https://www.perplexity.ai))

## Step-by-Step Setup

### 1. Navigate to Project Directory

```bash
cd /Users/ati/dev/resume-agent
```

### 2. Install Dependencies (Already Done ✅)

```bash
pip3 install -r requirements.txt
```

### 3. Configure API Key

Option A - Use the start script (easiest):
```bash
./start.sh
```
It will create `.env` for you if it doesn't exist.

Option B - Manual setup:
```bash
cp .env.example .env
nano .env  # or use any text editor
```

Add your Perplexity API key:
```
PERPLEXITY_API_KEY=pplx-xxxxxxxxxxxxx
GOAL_QUALIFIED_COUNT=3
GOAL_MIN_SCORE=75
```

### 4. Start the Agent

```bash
python3 main.py
```

Or use the start script:
```bash
./start.sh
```

### 5. Open Dashboard

Open your browser to: **http://localhost:8000**

### 6. Test It!

Drop some PDF resumes into the `./resumes/` folder and watch the magic happen!

## Quick Demo

Want to test it immediately? Here's what to do:

1. Start the agent: `python3 main.py`
2. Open dashboard: http://localhost:8000
3. Grab 3-5 PDF resumes from anywhere (real or sample)
4. Drop them into `./resumes/` folder
5. Watch the agent autonomously:
   - Detect new files
   - Extract text
   - Plan its actions
   - Score each resume
   - Make accept/reject decisions
   - Track progress toward goal
   - Stop when goal is achieved!

## What You'll See

### In Terminal:
```
🤖 Agent processing: john_doe_resume.pdf
📄 Extracting text from PDF...
🧠 Agent planning next action...
   Decision: score_resume - Evaluating candidate to reach goal
📊 Scoring resume...
   Score: 82/100 - ✅ ACCEPTED
   Progress: 1/3 qualified candidates
```

### On Dashboard:
- Real-time progress bar
- Live statistics (qualified count, acceptance rate)
- Detailed resume cards with scores
- Agent's reasoning for each decision
- Strengths and weaknesses breakdown

## Troubleshooting

### "PERPLEXITY_API_KEY not found"
- Make sure you created `.env` file
- Verify the API key is set correctly
- No quotes needed around the key

### "Module not found"
- Run: `pip3 install -r requirements.txt`

### Port 8000 already in use
- Edit `main.py` and change port: `uvicorn.run(app, host="0.0.0.0", port=8001)`

### PDFs not being detected
- Make sure files have `.pdf` extension
- Check terminal for error messages
- Agent only processes each file once

## Configuration Options

Edit `.env` to customize:

- `GOAL_QUALIFIED_COUNT`: How many qualified candidates to find (default: 3)
- `GOAL_MIN_SCORE`: Minimum score to be qualified (default: 75)
- `PERPLEXITY_API_KEY`: Your API key

## Resetting the Agent

Two ways to reset:

1. **Via Dashboard**: Click "Reset Agent" button
2. **Manually**: Delete `data/agent_state.json` and `data/results.json`

## Next Steps

Once it's working:

1. **Customize scoring**: Edit the prompt in `agent.py` → `score_resume()`
2. **Adjust goals**: Change values in `.env`
3. **Add features**: Extend the agent with new capabilities
4. **Deploy**: Run on a server for 24/7 operation

## Key Files

- `agent.py` - Core agent logic and LLM integration
- `monitor.py` - File watching for autonomous detection
- `main.py` - FastAPI server and web interface
- `templates/index.html` - Dashboard UI
- `.env` - Your configuration (secret!)

## Need Help?

Check the main README.md for more details and API documentation.

---

**You're ready to demo AI agent autonomy! 🎉**

Remember: This demonstrates the key capabilities of an autonomous agent:
- ✅ Autonomous triggering (no manual intervention)
- ✅ Goal-driven behavior (works toward objective)
- ✅ Multi-step planning (LLM decides actions)
- ✅ Continuous operation (monitors 24/7)
