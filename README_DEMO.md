# 🤖 AI Resume Screening Agent - Web Demo

**Fully autonomous web-based demonstration** of AI agent capabilities.

## 🎯 What This Demo Shows

This demo showcases **true AI agent autonomy**:

1. ✅ **One-Click Start** - Click "Start Demo" and watch the agent work
2. ✅ **Autonomous Processing** - Agent processes 5 resumes automatically
3. ✅ **Goal-Driven Behavior** - Stops when 3 qualified candidates found
4. ✅ **Real-Time Updates** - See live progress, scores, and decisions
5. ✅ **No Manual Intervention** - Completely hands-off once started

## 🚀 Quick Start

### 1. Run the Demo

```bash
cd /Users/ati/dev/resume-agent2
python3 main_demo.py
```

### 2. Open Browser

Navigate to: **http://localhost:8001**

### 3. Click "Start Demo"

That's it! Watch the agent:
- Automatically pick resumes in random order
- Extract and analyze each resume
- Make accept/reject decisions
- Track progress toward goal
- Display results in real-time
- Stop when goal is achieved

## 🎬 Demo Features

### Web Interface Controls

- **▶️ Start Demo** - Begin automated processing
- **⏸ Pause** - Pause the demo mid-processing
- **🔄 Reset** - Clear all results and start over

### Real-Time Display

- **Progress Bar** - Visual goal progress (0/3 → 3/3)
- **Live Stats** - Qualified count, total processed, acceptance rate
- **Current File** - Shows which resume is being processed
- **Resume Cards** - Detailed scores appear as they're processed
- **Goal Banner** - Celebration when goal is achieved!

## 📊 What You'll See

```
1. Click "Start Demo"
   ↓
2. Status appears: "Processing resumes..."
   ↓
3. Each resume shows:
   - Filename being processed
   - Score calculation (0-100)
   - Category breakdowns
   - Accept/Reject decision
   ↓
4. Progress bar fills up (1/3 → 2/3 → 3/3)
   ↓
5. Goal Achieved! Banner appears
   ↓
6. Demo completes - all results displayed
```

## 🔧 Technical Details

### Port

- Web Demo: **http://localhost:8001** (port 8001)
- Original version runs on port 8000

### Files

- `main_demo.py` - FastAPI server for web demo
- `demo_controller.py` - Autonomous demo orchestration
- `templates/demo.html` - Web interface
- `agent.py` - Core AI agent logic
- `sample_resumes/` - 5 test resumes

### How It Works

1. **Demo Controller** manages the automation
2. **Random Order** - Resumes processed in shuffled order
3. **Simulated Delays** - 1.5-3s per resume (realistic timing)
4. **Server-Sent Events** - Real-time updates to browser
5. **Goal Tracking** - Automatically stops at 3 qualified candidates

## 💡 Use Cases

Perfect for:

- **Live Presentations** - Impressive visual demonstration
- **Client Demos** - Show AI capabilities without technical setup
- **Product Showcases** - Highlight autonomous agent features
- **Proof of Concept** - Validate AI screening approach

## 🎯 Key Differentiators

### vs. Traditional Resume Screening Tools:

| Feature | Traditional Tools | This Agent |
|---------|------------------|------------|
| Manual upload | ✅ Required | ❌ Automatic |
| Processing | One-by-one clicks | Fully automated |
| Goal awareness | ❌ No | ✅ Yes |
| Decision making | Rule-based | LLM-powered |
| Real-time updates | ❌ No | ✅ Yes |
| Autonomous | ❌ No | ✅ Yes |

## 📝 Notes

- **API Key Required** - Make sure `.env` has your Perplexity API key
- **Sample Resumes** - Uses 5 pre-generated resumes from `sample_resumes/`
- **Reset Anytime** - Click "Reset" to clear and run again
- **Pause/Resume** - Control demo flow during presentation

## 🎉 Demo Script

**30-Second Pitch:**

> "This is an autonomous AI agent that screens resumes. Watch - I click one button, and the agent automatically processes resumes, makes decisions, tracks progress toward a goal, and stops when the goal is achieved. No manual intervention needed."

**Live Demo:**
1. "Let me show you - clicking Start Demo now..."
2. "See it working? Processing resumes one by one automatically"
3. "Check the progress bar filling up - 1/3, 2/3..."
4. "And... Goal Achieved! Found 3 qualified candidates"
5. "All of this happened autonomously with zero manual work"

---

**Ready to impress! 🚀**
