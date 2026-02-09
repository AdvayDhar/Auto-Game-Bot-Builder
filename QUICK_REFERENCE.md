# ✅ AI Game Bot Builder - Quick Reference

## 🚀 Quick Start Checklist

### Setup (5 minutes)
- [ ] Install Python 3.8+
- [ ] Run: `pip install -r requirements.txt`
- [ ] Get Gemini API key from https://makersuite.google.com/app/apikey
- [ ] Open your game in windowed mode (not fullscreen)

### Running the Bot (2 minutes)
- [ ] Run: `python3 main.py`
- [ ] Click "Select Top-Left Corner"
- [ ] Click upper-left of game window → Press ENTER
- [ ] Click "Select Bottom-Right Corner"
- [ ] Click lower-right of game window → Press ENTER
- [ ] Enter game name (e.g., "Snake")
- [ ] Enter Gemini API key
- [ ] Click "START BOT"

### Optional: Tutorial Phase
- [ ] Complete game tutorial manually
- [ ] Press ENTER when done (or 's' to skip)
- [ ] Bot captures and analyzes tutorial

### Monitoring
- [ ] Watch console output for decisions
- [ ] See Gemini prompts and responses
- [ ] Track API call count
- [ ] Observe bot learning

## 📋 File Checklist

### Core Files (Required)
- [x] main.py - Entry point
- [x] overlay_interface.py - GUI
- [x] screen_capture.py - Screen capture
- [x] gemini_controller.py - AI logic
- [x] bot_executor.py - Action execution
- [x] requirements.txt - Dependencies

### Documentation (Helpful)
- [x] README.md - Full documentation
- [x] CONFIG_GUIDE.md - Configuration help
- [x] PROJECT_SUMMARY.md - Technical overview

### Examples & Tools (Optional)
- [x] demo.py - Test without game
- [x] example_config_snake.json - Config example
- [x] quick_start.sh - Setup script

## 🎯 Features Implemented

### Interface ✅
- [x] Yellow border (#FFD700)
- [x] Frame selection system
- [x] Click + ENTER workflow
- [x] Status indicators
- [x] Console output
- [x] Game name input
- [x] API key input
- [x] START button

### Bot Intelligence ✅
- [x] Skeleton bot creation
- [x] Tutorial learning
- [x] Screenshot analysis
- [x] Video analysis (5 sec buffer)
- [x] Decision making
- [x] Action execution
- [x] Continuous learning

### Optimization ✅
- [x] Smart triggers
- [x] Rate limiting
- [x] API call minimization
- [x] Context pruning
- [x] Efficient capture

### Controls ✅
- [x] Keyboard (WASD, arrows, etc)
- [x] Mouse (click, position)
- [x] Timing control
- [x] Multi-key support

## 📊 Expected Behavior

### Initialization
```
1. Gemini creates skeleton bot
2. Identifies game type
3. Sets trigger intervals
4. Defines resources to track
```

### Gameplay Loop
```
1. Capture screen continuously
2. Check triggers
3. Screenshot/video → Gemini
4. Get decision + reasoning
5. Execute action
6. Update state
7. Learn from mistakes
```

### Learning Progression
```
Minute 1-5:   Learning controls
Minute 5-15:  Understanding mechanics
Minute 15-30: Developing strategy
Minute 30+:   Optimizing performance
```

## 🔍 Troubleshooting

### Common Issues
| Problem | Solution |
|---------|----------|
| Can't select frame | Make game window visible |
| No API response | Check API key, check rate limit |
| Bot not moving | Ensure game has focus |
| Too many API calls | Increase screenshot interval |
| JSON parse error | Check Gemini response in console |

### Quick Fixes
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Test without game
python3 demo.py

# Check Python version
python3 --version  # Need 3.8+

# Verify imports
python3 -c "import cv2, mss, google.generativeai; print('OK')"
```

## 📈 Performance Targets

### API Calls
- Target: 10-15 calls/minute
- Free tier limit: 15 calls/minute
- Screenshot interval: 5 seconds
- Video on: Death, level complete only

### Response Time
- Screen capture: ~10ms
- Gemini response: 2-4 seconds
- Action execution: ~50ms
- Total cycle: 2-4 seconds

### Success Metrics
- Bot learns controls: Within 5 minutes
- First successful game: Within 15 minutes
- Consistent performance: After 30 minutes

## 💡 Pro Tips

1. **Start Simple**: Test on easy games first (Snake, Pac-Man)
2. **Monitor Console**: Watch Gemini's reasoning process
3. **Be Patient**: Bot learns gradually over time
4. **Adjust Intervals**: Tune screenshot timing for your game
5. **Use Tutorial**: Let bot observe tutorial if available

## 🎮 Recommended Games to Try

### Easy (Good for Testing)
- Snake
- Pac-Man
- Flappy Bird
- Simple platformers

### Medium
- Chess
- Checkers
- Tetris
- Tower Defense

### Advanced
- Action games
- Racing games
- Complex platformers
- Strategy games

## 📝 API Key Safety

- ✅ Never commit API key to git
- ✅ Don't share API key
- ✅ Key is only stored in memory
- ✅ Can use environment variable
- ✅ Free tier available

## 🎓 What You'll Learn

- AI vision API integration
- Computer vision basics
- GUI development
- Automation techniques
- Rate limiting strategies
- Dynamic configuration
- Software architecture

## 📞 Need Help?

1. Check README.md for full documentation
2. Read CONFIG_GUIDE.md for tuning
3. Run demo.py to test without game
4. Check console output for errors
5. Verify API key is valid

## ✨ Quick Commands

```bash
# Install
pip install -r requirements.txt

# Run demo
python3 demo.py

# Run bot
python3 main.py

# Test imports
python3 -c "import cv2; import mss; print('Ready!')"
```

---

**Remember**: This is an educational project. Use responsibly and have fun learning! 🎮🤖
