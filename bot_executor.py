import time
import pyautogui
from pynput.keyboard import Key, Controller as KeyboardController
from pynput.mouse import Button, Controller as MouseController
import threading
from typing import Dict, Any
import sys
import os

class BotExecutor:
    def __init__(self, screen_capture, gemini_controller):
        self.screen_capture = screen_capture
        self.gemini = gemini_controller
        
        self.keyboard = KeyboardController()
        self.mouse = MouseController()
        
        self.running = False
        self.game_state = {
            'score': 0,
            'health': 100,
            'time_elapsed': 0,
            'deaths': 0,
            'level': 1,
            'recent_events': []
        }
        
        self.last_screenshot_time = 0
        self.last_video_time = 0
        
        # Performance tracking
        self.actions_taken = 0
        self.successful_actions = 0
        
        # Generated bot logic
        self.bot_logic = None
        self.use_generated_bot = False
        
    def run(self):
        """Main bot execution loop"""
        print("="*80)
        print("BOT EXECUTOR STARTED")
        print("="*80)
        
        # Initialize skeleton bot
        print("\nInitializing skeleton bot configuration...")
        self.gemini.initialize_skeleton_bot()
        
        # Optional: Tutorial phase
        self.run_tutorial_phase()
        
        # Generate actual bot code
        print("\n" + "="*80)
        print("GENERATING BOT CODE")
        print("="*80)
        print("Taking initial screenshot to generate bot code...")
        
        initial_screenshot = self.screen_capture.capture_screenshot()
        screenshot_b64 = self.screen_capture.get_screenshot_base64(initial_screenshot)
        
        print("Asking Gemini to generate Python bot code...")
        bot_code = self.gemini.generate_bot_code(screenshot_b64)
        
        # Save and try to load the generated bot
        self.save_and_load_bot_code(bot_code)
        
        self.running = True
        start_time = time.time()
        
        # Start continuous screen capture thread
        capture_thread = threading.Thread(target=self.continuous_capture, daemon=True)
        capture_thread.start()
        
        print("\nStarting main bot loop...")
        
        while self.running:
            try:
                self.game_state['time_elapsed'] = time.time() - start_time
                
                # Decide whether to take screenshot or video
                if self.gemini.should_take_video(self.game_state):
                    self.handle_video_analysis()
                elif self.gemini.should_take_screenshot(self.last_screenshot_time, self.game_state):
                    self.handle_screenshot_analysis()
                
                # Small delay to prevent overwhelming the system
                time.sleep(0.1)
                
            except KeyboardInterrupt:
                print("\nBot stopped by user")
                self.running = False
                break
            except Exception as e:
                print(f"ERROR in bot loop: {str(e)}")
                time.sleep(1)
    
    def continuous_capture(self):
        """Continuously capture frames for video buffer"""
        while self.running:
            frame = self.screen_capture.capture_screenshot()
            self.screen_capture.add_to_video_buffer(frame)
            time.sleep(1.0 / self.screen_capture.fps)
    
    def run_tutorial_phase(self):
        """Optional tutorial learning phase"""
        print("\n" + "="*80)
        print("TUTORIAL PHASE")
        print("="*80)
        print("If your game has a tutorial, complete it manually.")
        print("Press ENTER when tutorial is complete to continue...")
        print("Or press 's' to skip tutorial phase")
        
        # Wait for user input
        import sys
        import select
        
        # Simple input wait (works on Linux)
        try:
            user_input = input()
            if user_input.lower() != 's':
                print("Capturing tutorial frames for analysis...")
                
                # Capture a few tutorial screenshots
                tutorial_frames = []
                for i in range(5):
                    print(f"Capturing frame {i+1}/5...")
                    frame = self.screen_capture.capture_screenshot()
                    frame_b64 = self.screen_capture.get_screenshot_base64(frame)
                    tutorial_frames.append(frame_b64)
                    time.sleep(2)
                
                print("Analyzing tutorial with Gemini...")
                analysis = self.gemini.analyze_tutorial(tutorial_frames)
                print("\nTutorial Analysis:")
                print(analysis)
                
                # Update config based on tutorial
                if 'controls_observed' in analysis:
                    self.gemini.update_config({
                        'controls': {'mappings': analysis['controls_observed']}
                    })
        except:
            print("Skipping tutorial phase")
    
    def save_and_load_bot_code(self, code: str):
        """Save generated bot code and try to load it"""
        # Save the code to a file
        bot_file = 'generated_bot.py'
        
        try:
            with open(bot_file, 'w') as f:
                f.write(code)
            
            print(f"\n✓ Bot code saved to {bot_file}")
            print("\n" + "="*80)
            print("GENERATED BOT CODE:")
            print("="*80)
            print(code)
            print("="*80 + "\n")
            
            # Try to import and use the generated bot
            import importlib.util
            spec = importlib.util.spec_from_file_location("generated_bot", bot_file)
            bot_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(bot_module)
            
            # Look for BotLogic class
            if hasattr(bot_module, 'BotLogic'):
                self.bot_logic = bot_module.BotLogic()
                self.use_generated_bot = True
                print("✓ Successfully loaded generated bot logic!")
            else:
                print("⚠ Generated code doesn't have BotLogic class, using API-based decisions")
                self.use_generated_bot = False
                
        except Exception as e:
            print(f"⚠ Error loading generated bot code: {str(e)}")
            print("Falling back to API-based decision making")
            self.use_generated_bot = False
    
    def handle_screenshot_analysis(self):
        """Capture screenshot and get action from Gemini or generated bot"""
        print(f"\n[{time.time():.2f}] Taking screenshot for analysis...")
        
        screenshot = self.screen_capture.capture_screenshot()
        screenshot_b64 = self.screen_capture.get_screenshot_base64(screenshot)
        self.last_screenshot_time = time.time()
        
        # Try to use generated bot logic first
        if self.use_generated_bot and self.bot_logic:
            try:
                print("Using generated bot logic...")
                
                # Analyze game state using generated bot
                game_state = self.bot_logic.analyze_game_state(screenshot)
                print(f"Game state from bot: {game_state}")
                
                # Get action decision
                decision = self.bot_logic.decide_action(game_state)
                print(f"Decision from bot: {decision}")
                
                # Update our game state
                self.game_state.update(game_state)
                
            except Exception as e:
                print(f"Error using generated bot: {str(e)}")
                print("Falling back to API-based decision...")
                self.use_generated_bot = False
                decision = self._get_api_decision(screenshot_b64)
        else:
            # Use API-based decision
            decision = self._get_api_decision(screenshot_b64)
        
        # Execute recommended action
        if 'recommended_action' in decision:
            self.execute_action(decision['recommended_action'])
        
        # Update recent events
        if 'threats' in decision:
            self.game_state['recent_events'].extend(decision.get('threats', []))
        if 'opportunities' in decision:
            self.game_state['recent_events'].extend(decision.get('opportunities', []))
        
        # Keep only last 10 events
        self.game_state['recent_events'] = self.game_state['recent_events'][-10:]
    
    def _get_api_decision(self, screenshot_b64: str) -> Dict:
        """Get decision from Gemini API"""
        # Prepare context
        context = {
            'game_state': self.game_state,
            'current_config': self.gemini.get_config()
        }
        
        # Get decision from Gemini
        decision = self.gemini.analyze_screenshot(screenshot_b64, context)
        
        print(f"Decision received: {decision}")
        
        # Update game state based on detected resources
        if 'resources_detected' in decision:
            for resource, value in decision['resources_detected'].items():
                self.game_state[resource] = value
        
        return decision
    
    def handle_video_analysis(self):
        """Capture video buffer and analyze with Gemini"""
        print(f"\n[{time.time():.2f}] Capturing video for analysis...")
        
        video_frames = self.screen_capture.get_video_buffer_base64(duration_seconds=5)
        self.last_video_time = time.time()
        
        if len(video_frames) < 3:
            print("Not enough frames in buffer, skipping video analysis")
            return
        
        # Prepare context
        context = {
            'game_state': self.game_state,
            'trigger': self.game_state.get('recent_events', ['unknown'])[-1]
        }
        
        # Get analysis from Gemini
        analysis = self.gemini.analyze_gameplay_video(video_frames, context)
        
        print(f"Video analysis: {analysis}")
        
        # Apply config changes
        if 'config_changes' in analysis:
            self.gemini.update_config(analysis['config_changes'])
        
        # Update behavior based on learning
        if 'behavior_updates' in analysis:
            print("Behavior updates identified:")
            for update in analysis['behavior_updates']:
                print(f"  - {update}")
    
    def execute_action(self, action: Dict[str, Any]):
        """Execute the action recommended by Gemini"""
        action_type = action.get('type', 'wait')
        
        print(f"Executing action: {action_type} - {action.get('reason', 'no reason')}")
        
        try:
            if action_type == 'keyboard':
                key = action.get('key', '')
                self.press_key(key)
                self.actions_taken += 1
                
            elif action_type == 'mouse':
                x = action.get('x', 0)
                y = action.get('y', 0)
                button = action.get('button', 'left')
                self.click_mouse(x, y, button)
                self.actions_taken += 1
                
            elif action_type == 'wait':
                duration = action.get('duration', 0.5)
                time.sleep(duration)
                
            else:
                print(f"Unknown action type: {action_type}")
                
        except Exception as e:
            print(f"ERROR executing action: {str(e)}")
    
    def press_key(self, key_name: str):
        """Press a keyboard key"""
        key_map = {
            'w': 'w',
            'a': 'a',
            's': 's',
            'd': 'd',
            'space': Key.space,
            'enter': Key.enter,
            'up': Key.up,
            'down': Key.down,
            'left': Key.left,
            'right': Key.right,
            'esc': Key.esc,
            'tab': Key.tab
        }
        
        key = key_map.get(key_name.lower(), key_name)
        
        try:
            self.keyboard.press(key)
            time.sleep(0.05)
            self.keyboard.release(key)
            print(f"Pressed key: {key_name}")
        except Exception as e:
            print(f"Failed to press key {key_name}: {str(e)}")
    
    def click_mouse(self, x: int, y: int, button: str = 'left'):
        """Click mouse at position"""
        # Convert to screen coordinates (relative to game window)
        screen_x = self.screen_capture.top_left[0] + x
        screen_y = self.screen_capture.top_left[1] + y
        
        button_map = {
            'left': Button.left,
            'right': Button.right,
            'middle': Button.middle
        }
        
        btn = button_map.get(button.lower(), Button.left)
        
        try:
            self.mouse.position = (screen_x, screen_y)
            time.sleep(0.05)
            self.mouse.click(btn)
            print(f"Clicked {button} at ({x}, {y})")
        except Exception as e:
            print(f"Failed to click mouse: {str(e)}")
    
    def stop(self):
        """Stop the bot"""
        self.running = False
        print("\nBot stopped")
        print(f"Actions taken: {self.actions_taken}")
        print(f"API calls made: {self.gemini.api_call_count}")
