"""
Demo script to test the Gemini controller without running the full bot.
This simulates API calls and shows how the bot learns and makes decisions.
"""

import json
import sys

# Mock Gemini API for testing without API key
class MockGeminiController:
    def __init__(self, api_key, game_name):
        self.game_name = game_name
        self.config = {}
        self.api_call_count = 0
        
    def call_gemini(self, prompt, image_data=None, images=None):
        """Mock Gemini call that returns example responses"""
        self.api_call_count += 1
        
        print("\n" + "="*80)
        print("PROMPT TO GEMINI:")
        print("="*80)
        print(prompt)
        print("="*80)
        
        # Generate mock response based on prompt content
        if "skeleton bot configuration" in prompt.lower():
            response = self.mock_skeleton_response()
        elif "tutorial" in prompt.lower():
            response = self.mock_tutorial_response()
        elif "gameplay sequence" in prompt.lower():
            response = self.mock_video_analysis_response()
        elif "screenshot" in prompt.lower():
            response = self.mock_screenshot_response()
        else:
            response = '{"message": "Unknown request type"}'
        
        print("\n" + "="*80)
        print("GEMINI RESPONSE:")
        print("="*80)
        print(response)
        print("="*80 + "\n")
        
        return response
    
    def mock_skeleton_response(self):
        return json.dumps({
            "controls": {
                "available_keys": ["w", "a", "s", "d", "space", "enter", "mouse_left"],
                "mappings": {
                    "w": "Move up",
                    "a": "Move left",
                    "s": "Move down",
                    "d": "Move right",
                    "space": "Jump/Action",
                    "enter": "Start/Confirm"
                },
                "description": "Standard WASD movement controls"
            },
            "common_patterns": {
                "game_not_started": {
                    "detection": "Look for Start button or Press Enter text",
                    "action": "Press ENTER key"
                },
                "game_over": {
                    "detection": "Look for Game Over text or final score screen",
                    "action": "Press ENTER or click Restart button"
                },
                "pause_menu": {
                    "detection": "Look for Paused text or dimmed screen",
                    "action": "Press ESC or click Resume"
                }
            },
            "trigger_strategy": {
                "screenshot_interval_seconds": 3,
                "video_triggers": ["death", "level_complete", "boss_fight", "power_up_collected"],
                "screenshot_triggers": ["menu_appear", "high_score", "new_resource", "health_critical"],
                "data_to_include": ["score", "time", "health", "level"]
            },
            "game_type": "fast_paced",
            "initial_resources": ["score", "health", "lives"]
        }, indent=2)
    
    def mock_tutorial_response(self):
        return json.dumps({
            "objective": "Survive as long as possible while collecting points",
            "controls_observed": {
                "w": "Move character up",
                "a": "Move character left",
                "s": "Move character down",
                "d": "Move character right",
                "space": "Jump over obstacles"
            },
            "resources": [
                {"name": "score", "description": "Points earned by collecting items"},
                {"name": "health", "description": "Life points, depleted by obstacles"},
                {"name": "coins", "description": "Collectible items worth +10 points each"}
            ],
            "mechanics": [
                "Avoid red obstacles that reduce health",
                "Collect yellow coins for points",
                "Jump over gaps using spacebar",
                "Game speeds up over time"
            ],
            "recommendations": "Focus on survival first, collect coins when safe. Use jump sparingly to maintain control."
        }, indent=2)
    
    def mock_video_analysis_response(self):
        return json.dumps({
            "observations": [
                "Bot died by colliding with obstacle on the right",
                "Failed to jump at the correct moment",
                "Coin was visible but bot moved away from it"
            ],
            "new_resources": [
                {
                    "name": "red_obstacle",
                    "detection_method": "Red colored rectangular regions in game area"
                }
            ],
            "behavior_updates": [
                {
                    "situation": "When red obstacle detected ahead",
                    "action": "Either jump over it or move to different lane"
                },
                {
                    "situation": "When coin is visible and path is clear",
                    "action": "Move toward coin position"
                }
            ],
            "config_changes": {
                "resources": {
                    "red_obstacle": {
                        "type": "threat",
                        "detection": "red color region",
                        "response": "avoid or jump"
                    }
                }
            },
            "new_triggers": ["obstacle_approaching", "coin_in_range"]
        }, indent=2)
    
    def mock_screenshot_response(self):
        import random
        
        actions = [
            {
                "type": "keyboard",
                "key": "d",
                "reason": "Move right to collect visible coin"
            },
            {
                "type": "keyboard",
                "key": "space",
                "reason": "Jump over approaching obstacle"
            },
            {
                "type": "keyboard",
                "key": "w",
                "reason": "Move up to avoid obstacle in current lane"
            },
            {
                "type": "wait",
                "duration": 0.5,
                "reason": "Current path is safe, maintain course"
            }
        ]
        
        return json.dumps({
            "game_state": "playing",
            "resources_detected": {
                "score": random.randint(100, 500),
                "health": random.randint(50, 100),
                "coin_position": {"x": 320, "y": 240}
            },
            "threats": ["obstacle_approaching"] if random.random() > 0.5 else [],
            "opportunities": ["coin_nearby"] if random.random() > 0.3 else [],
            "recommended_action": random.choice(actions)
        }, indent=2)


def run_demo():
    """Run a demo of the bot decision-making process"""
    print("🎮 AI Game Bot Builder - Demo Mode")
    print("="*80)
    print("This demo simulates how the bot learns and plays a game")
    print("No API key needed - using mock responses")
    print("="*80 + "\n")
    
    # Initialize mock controller
    game_name = "Demo Game"
    controller = MockGeminiController("mock_api_key", game_name)
    
    # Step 1: Initialize skeleton bot
    print("\n📋 STEP 1: Initializing Skeleton Bot")
    print("-" * 80)
    skeleton_prompt = f"""You are building a bot for the game: {game_name}

Create a skeleton bot configuration with these components. Return ONLY valid JSON, no explanations:"""
    
    response = controller.call_gemini(skeleton_prompt)
    config = json.loads(response)
    print("\n✓ Skeleton bot initialized")
    
    # Step 2: Tutorial analysis
    print("\n📚 STEP 2: Analyzing Tutorial")
    print("-" * 80)
    tutorial_prompt = f"""Analyze these tutorial/gameplay images for {game_name}.

Identify:
1. Main objective
2. Controls and their effects
3. Resources (score, health, items, enemies)
4. Win/loss conditions
5. Special mechanics"""
    
    response = controller.call_gemini(tutorial_prompt, images=["mock_image_1", "mock_image_2"])
    tutorial_analysis = json.loads(response)
    print("\n✓ Tutorial analyzed and controls learned")
    
    # Step 3: Gameplay screenshots
    print("\n🎯 STEP 3: Making Gameplay Decisions")
    print("-" * 80)
    
    for i in range(3):
        print(f"\nScreenshot #{i+1}")
        screenshot_prompt = f"""Analyze this game screenshot for {game_name}.

Determine:
1. Current game state
2. Resources visible
3. Immediate threats/opportunities
4. Recommended next action"""
        
        response = controller.call_gemini(screenshot_prompt, image_data="mock_screenshot")
        decision = json.loads(response)
        
        action = decision.get('recommended_action', {})
        print(f"\n→ Decision: {action.get('type', 'wait').upper()}")
        print(f"→ Reason: {action.get('reason', 'No reason provided')}")
        
        import time
        time.sleep(1)
    
    # Step 4: Video analysis after failure
    print("\n💀 STEP 4: Analyzing Death Sequence")
    print("-" * 80)
    video_prompt = f"""Analyze this gameplay sequence where the bot died.

Identify:
1. What went wrong
2. New resources or mechanics observed
3. Recommended bot behavior changes"""
    
    response = controller.call_gemini(video_prompt, images=["frame_1", "frame_2", "frame_3"])
    video_analysis = json.loads(response)
    
    print("\n✓ Learning from mistakes:")
    for obs in video_analysis.get('observations', []):
        print(f"  • {obs}")
    
    print("\n✓ Behavior updates:")
    for update in video_analysis.get('behavior_updates', []):
        print(f"  • {update.get('situation')}: {update.get('action')}")
    
    # Summary
    print("\n" + "="*80)
    print("📊 DEMO SUMMARY")
    print("="*80)
    print(f"Total API calls made: {controller.api_call_count}")
    print(f"Game analyzed: {game_name}")
    print("\nBot learning process:")
    print("  1. ✓ Created skeleton configuration")
    print("  2. ✓ Learned controls from tutorial")
    print("  3. ✓ Made real-time gameplay decisions")
    print("  4. ✓ Analyzed failures to improve")
    print("\nThe real bot would now continue playing and improving!")
    print("="*80)


if __name__ == "__main__":
    run_demo()
