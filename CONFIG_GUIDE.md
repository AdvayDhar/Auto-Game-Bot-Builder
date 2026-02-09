# 🎮 Bot Configuration Guide

This guide explains how the AI bot learns and how you can influence its behavior.

## 🧠 How Learning Works

### 1. Skeleton Bot Phase
When you start the bot, Gemini creates a base configuration:

```json
{
  "controls": {
    "available_keys": ["w", "a", "s", "d", "space", "enter"],
    "mappings": {"w": "move up", ...}
  },
  "common_patterns": {
    "game_not_started": {...},
    "game_over": {...}
  },
  "trigger_strategy": {
    "screenshot_interval_seconds": 5,
    "video_triggers": ["death", "level_complete"],
    "screenshot_triggers": ["menu_appear", "high_score"]
  }
}
```

### 2. Tutorial Learning (Optional)
- Bot captures 5 frames during tutorial
- Learns controls, objectives, and mechanics
- Updates configuration with observed patterns

### 3. Adaptive Gameplay
- Takes screenshots at intervals
- Analyzes game state
- Makes decisions
- Learns from mistakes through video analysis

## 📊 Trigger System

### When Gemini is Called

**Regular Screenshots** (Every N seconds)
- Default: 5 seconds
- Used for: Turn-based games, slow-paced exploration
- Cost: ~1 API call per 5 seconds

**Video Analysis** (On specific events)
- Triggered by: Death, level complete, boss fight
- Captures: Last 5 seconds before event
- Used for: Learning what went wrong
- Cost: ~1 API call per trigger event

**Smart Triggers** (Condition-based)
- High score achieved
- New resource detected
- Menu appeared
- Health critical

### Customizing Triggers

Gemini decides these automatically, but here's what it considers:

**Fast-Paced Games** (Snake, Flappy Bird)
```json
{
  "screenshot_interval_seconds": 2,
  "video_triggers": ["death", "high_score"],
  "game_type": "fast_paced"
}
```

**Turn-Based Games** (Chess, Checkers)
```json
{
  "screenshot_interval_seconds": 10,
  "video_triggers": ["game_over"],
  "game_type": "turn_based"
}
```

## 🎯 Decision Making Process

### Screenshot Analysis
1. **Capture** current game state
2. **Detect** resources (score, health, items)
3. **Identify** threats and opportunities
4. **Decide** next action with reasoning
5. **Execute** the action

### Example Decision Flow
```
Screenshot → [Gemini Analysis] →
{
  "game_state": "playing",
  "resources": {"score": 100, "health": 75},
  "threats": ["enemy_approaching"],
  "recommended_action": {
    "type": "keyboard",
    "key": "space",
    "reason": "Jump over approaching enemy"
  }
}
→ Press spacebar
```

## 🔧 Optimizing API Usage

### Free Tier Limits
- 15 requests per minute
- 1,500 requests per day
- Bot automatically rate-limits to 4 seconds between calls

### Minimizing Calls

**1. Increase Screenshot Interval**
- Slower games: 10-15 seconds
- Medium games: 5 seconds
- Fast games: 2-3 seconds

**2. Selective Video Analysis**
Only trigger on:
- Deaths (learn from mistakes)
- Level completions (learn progression)
- First time seeing new mechanic

**3. Skeleton Bot Handles**
Without calling Gemini:
- Pressing start button
- Detecting game over
- Basic pause/resume
- Known patterns

### API Call Estimate

**Conservative Setup** (10 sec interval, minimal triggers)
- Screenshots: 6 calls/minute
- Video analysis: 1-2 calls/minute
- Total: ~8 calls/minute ✅ Within limit

**Aggressive Setup** (2 sec interval, many triggers)
- Screenshots: 30 calls/minute
- Video analysis: 5 calls/minute
- Total: 35 calls/minute ❌ Exceeds limit

## 🎮 Game-Specific Tips

### Arcade Games (Snake, Pac-Man)
```
Recommended:
- screenshot_interval: 2 seconds
- video_on: death, high_score
- focus: reaction speed, pattern recognition
```

### Platformers (Mario-style)
```
Recommended:
- screenshot_interval: 3 seconds
- video_on: death, level_complete
- focus: obstacle avoidance, timing
```

### Strategy Games (Chess, Tower Defense)
```
Recommended:
- screenshot_interval: 10 seconds
- video_on: game_over
- focus: long-term planning
```

### Action Games (Shooters, Racing)
```
Recommended:
- screenshot_interval: 2 seconds
- video_on: death, checkpoint
- focus: real-time decision making
```

## 📝 Context Data

What the bot sends to Gemini with each request:

### Always Included
- Current screenshot/video
- Game configuration
- Recent events

### Optionally Included (Gemini decides)
- Score
- Health/Lives
- Time elapsed
- Level/Stage
- Resources collected
- Deaths count

## 🔍 Resource Detection

### Automatic Detection
Gemini can identify:
- Score displays
- Health bars
- Items to collect
- Enemies
- Obstacles
- UI elements

### Color-Based Detection
For simple games, bot can detect by color:
```python
# Red obstacles
red_regions = detect_color_region(
    lower=(0, 100, 100),
    upper=(10, 255, 255)
)

# Yellow coins
coin_regions = detect_color_region(
    lower=(20, 100, 100),
    upper=(30, 255, 255)
)
```

## 🚀 Performance Tuning

### If Bot is Too Slow
- Increase screenshot interval
- Reduce video triggers
- Use skeleton bot for more patterns

### If Bot is Too Random
- Decrease screenshot interval
- Add more video analysis
- Provide better game name/description

### If Hitting API Limits
- Increase interval to 6-8 seconds
- Limit video to deaths only
- Use skeleton bot extensively

## 💡 Best Practices

1. **Start Conservative**
   - 5 second intervals
   - Minimal triggers
   - Let bot learn gradually

2. **Monitor Console**
   - Watch Gemini's reasoning
   - See what it detects
   - Understand its decisions

3. **Provide Context**
   - Use specific game names
   - Complete tutorial if available
   - Let bot observe gameplay first

4. **Trust the Learning**
   - Bot improves over time
   - Analyzes failures
   - Adapts strategy

5. **Respect API Limits**
   - Free tier is limited
   - Be patient
   - Quality over quantity

## 📈 Expected Performance

### Learning Curve
- **Minutes 1-5**: Understanding basic controls
- **Minutes 5-15**: Learning game mechanics
- **Minutes 15-30**: Developing strategies
- **30+ minutes**: Optimizing performance

### Success Metrics
- Fewer API calls needed over time
- Longer survival in games
- Higher scores achieved
- Better decision reasoning

## 🐛 Debugging

### Check Console Output
Every Gemini call shows:
1. **Prompt sent** - What we asked
2. **Response received** - What Gemini said
3. **Decision made** - What action was taken

### Common Issues

**"Bot keeps dying the same way"**
→ Video analysis should trigger on death
→ Check if config is updating

**"Bot ignores resources"**
→ Gemini may not be detecting them
→ Provide better game description

**"Actions too slow"**
→ Reduce screenshot interval
→ Check system performance

**"Too many API calls"**
→ Increase interval
→ Remove unnecessary triggers

---

Remember: The bot is AI-powered and learns dynamically. Give it time to understand your game!
