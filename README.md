# 🎮 AI Game Bot Builder

An intelligent game bot that uses Google's Gemini AI to dynamically learn and play any game by analyzing screen captures, **generating custom Python bot code**, and adapting its strategy in real-time.

## 🌟 Features

### Dynamic Bot Code Generation ✨ NEW!
- **Gemini Writes the Bot**: AI generates actual Python code to play your game
- **Custom Bot Logic**: Creates game-specific analysis and decision-making code
- **Real-time Execution**: Generated code runs locally for faster decisions
- **Fallback to API**: If generated code fails, uses API-based decisions

### Dynamic Learning
- **Adaptive Bot Building**: Gemini analyzes gameplay to create custom bot configurations
- **Real-time Decision Making**: AI makes decisions based on live screenshots
- **Video Analysis**: Analyzes gameplay videos to learn from mistakes
- **Tutorial Learning**: Can observe and learn from in-game tutorials

### Intelligent Resource Management
- **Minimal API Calls**: Smart triggers determine when to call Gemini API
- **Rate Limiting**: Automatic rate limiting to stay within free tier limits
- **Skeleton Bot**: Pre-built patterns for common game scenarios
- **Context-Aware**: Includes relevant game state in API calls

### Game Support
- **Universal**: Works with any game (fast-paced or turn-based)
- **Screen Region Selection**: Select any portion of screen as game window
- **Flexible Controls**: Supports keyboard and mouse inputs
- **Multi-Game**: Can handle different game types with different strategies

## 📋 Requirements

- Python 3.8+
- Google Gemini API Key (Free tier available)
- Linux/Windows/Mac OS
- Game running on your screen

## 🚀 Installation

1. **Clone or download the project**
```bash
cd game_bot_builder
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Get Gemini API Key**
   - Go to https://makersuite.google.com/app/apikey
   - Create a new API key (free tier available)
   - Copy the API key

## 📖 Usage

### Step 1: Launch the Application
```bash
python main.py
```

### Step 2: Select Game Window
1. Click "Select Top-Left Corner"
2. Click on the upper-left corner of your game window
3. Press ENTER
4. Click "Select Bottom-Right Corner"
5. Click on the bottom-right corner of your game window
6. Press ENTER

### Step 3: Configure Bot
1. Enter the game name (e.g., "Snake", "Chess", "Minecraft")
2. Enter your Gemini API key
3. Click "START BOT"

### Step 4: Tutorial Phase (Optional)
- If your game has a tutorial, complete it manually
- The bot will capture and analyze tutorial frames
- Press ENTER when done, or 's' to skip

### Step 5: Watch the Bot Learn and Play
- The bot will start playing automatically
- Monitor the console output for decisions and learning
- Gemini's prompts and responses are printed in real-time

## 🎯 How It Works

### 1. Skeleton Bot Initialization
Gemini creates a base configuration with:
- **Controls**: Available keys and their mappings
- **Common Patterns**: Start button detection, game over handling
- **Triggers**: When to take screenshots/videos
- **Resource Tracking**: Score, health, items, etc.

### 2. Bot Code Generation ✨ NEW!
After skeleton initialization, Gemini:
- Analyzes an initial screenshot of your game
- **Generates complete Python code** with:
  - `BotLogic` class for game analysis
  - `analyze_game_state()` method using OpenCV
  - `decide_action()` method for decision making
  - Resource and threat detection logic
- Saves code to `generated_bot.py`
- Loads and executes the code locally

### 3. Dynamic Trigger System
The bot decides when to call Gemini based on:
- **Time Intervals**: Regular screenshots every N seconds
- **Event Triggers**: Deaths, level completion, new resources
- **Change Detection**: Significant screen changes
- **Video Capture**: Last 5 seconds before critical events

### 4. Decision Making Process
```
Screenshot → Generated Bot Code OR Gemini API → Action Decision → Execution
     ↓                                    ↓
  Context                          Fast local execution
     ↓                                    ↓
  Game state analysis              Or API if code fails
     ↓
  Recommended action with reasoning
```

**Two modes:**
1. **Generated Bot Mode** (Faster): Uses locally-executed Python code
2. **API Mode** (Fallback): Direct Gemini API calls

### 5. Continuous Learning
- Analyzes failures through video replay
- Updates bot configuration based on observations
- Discovers new resources and mechanics
- Adapts strategy over time

## 🔧 Configuration

### Game Types
- **fast_paced**: High-frequency screenshots, video analysis (Snake, Flappy Bird)
- **turn_based**: Lower frequency, screenshot-based (Chess, Checkers)

### Trigger Customization
Gemini decides:
- Screenshot interval (default: 5 seconds)
- Video triggers (death, boss fight, level complete)
- Screenshot triggers (menu appear, high score, new resource)
- Context data to include (score, time, health)

### API Call Optimization
- **Skeleton Bot**: Handles common patterns without API calls
- **Smart Triggers**: Only calls when learning is needed
- **Rate Limiting**: Respects free tier limits (15 calls/min)
- **Context Pruning**: Only sends relevant data

## 📊 Example Output

```
================================================================================
PROMPT TO GEMINI:
================================================================================
Analyze this game screenshot for Snake.

Current config:
{
  "controls": {
    "mappings": {"w": "move up", "s": "move down", "a": "move left", "d": "move right"}
  },
  ...
}

Context: {"score": 5, "health": 100, "time_elapsed": 23.4}

Determine:
1. Current game state
2. Resources visible (health, score, items)
3. Immediate threats/opportunities
4. Recommended next action
...
================================================================================

================================================================================
GEMINI RESPONSE:
================================================================================
{
  "game_state": "playing",
  "resources_detected": {
    "score": 5,
    "apple_position": {"x": 320, "y": 240}
  },
  "threats": ["wall_approaching", "self_collision_risk"],
  "opportunities": ["apple_nearby"],
  "recommended_action": {
    "type": "keyboard",
    "key": "d",
    "reason": "Turn right to avoid wall and approach apple"
  }
}
================================================================================
```

## 🎮 Supported Games

Works with virtually any game! Examples:
- **Arcade**: Snake, Pac-Man, Space Invaders
- **Platformers**: Mario-style games
- **Puzzle**: Tetris, Match-3
- **Strategy**: Chess, Checkers, Turn-based games
- **Action**: Shooting games, Racing games
- **Web Games**: Any browser-based game

## ⚙️ Advanced Features

### Resource Detection
- Color-based detection for game elements
- Template matching for UI elements
- OCR for text/score reading (can be added)

### Multi-Phase Learning
1. **Tutorial Phase**: Learn controls and mechanics
2. **Exploration Phase**: Discover resources and patterns
3. **Optimization Phase**: Improve performance
4. **Mastery Phase**: Consistent high-level play

### Error Recovery
- Detects game over and restarts
- Handles pause menus
- Recovers from stuck states

## 🐛 Troubleshooting

### "Failed to parse JSON from Gemini"
- Gemini sometimes adds explanatory text
- The code extracts JSON from the response
- Check console output for actual response

### "Rate limit exceeded"
- Free tier has 15 calls/minute limit
- Increase `screenshot_interval_seconds` in config
- Reduce video analysis frequency

### "Screen capture not working"
- Ensure game window is fully visible
- Try selecting frame boundaries again
- Check if game is running in fullscreen

### "Bot actions not working"
- Make sure game window has focus
- Some games may block automated input
- Try running with administrator privileges

## 📝 Tips for Best Results

1. **Clear Game Names**: Use specific names ("Snake" not "that game")
2. **Tutorial First**: Let bot observe tutorial if available
3. **Start Simple**: Test on simple games first
4. **Monitor Output**: Watch Gemini's reasoning
5. **API Key**: Keep your API key secure, don't commit to git

## 🔒 Security

- Never share your API key
- API key is stored only in memory
- Add `.env` to `.gitignore` if using environment variables

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- OCR for text/score detection
- More sophisticated resource tracking
- Game-specific optimizations
- Better error handling
- GUI improvements

## 🙏 Credits

- Built with Google Gemini AI
- Screen capture: mss, opencv-python
- Input simulation: pynput, pyautogui
- GUI: tkinter

---

**Note**: This bot is for educational purposes. Always respect game terms of service and don't use bots where prohibited.
