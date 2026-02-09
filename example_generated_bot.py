"""
Example of AI-generated bot code for Snake game.
This is what Gemini generates after analyzing your game screenshot.
"""

import cv2
import numpy as np

class BotLogic:
    """
    AI-generated bot logic for playing Snake.
    This code is created by Gemini based on analyzing the game.
    """
    
    def __init__(self):
        self.last_direction = None
        self.food_color_range = {
            'lower': np.array([0, 100, 100]),    # Red (HSV)
            'upper': np.array([10, 255, 255])
        }
        self.snake_color_range = {
            'lower': np.array([50, 100, 100]),   # Green (HSV)
            'upper': np.array([70, 255, 255])
        }
    
    def analyze_game_state(self, screenshot):
        """
        Analyze the current game screenshot.
        
        Args:
            screenshot: numpy array (BGR format)
            
        Returns:
            dict with game state information
        """
        game_state = {
            'snake_positions': [],
            'food_position': None,
            'score': 0,
            'game_over': False,
            'snake_head': None
        }
        
        # Convert to HSV for color detection
        hsv = cv2.cvtColor(screenshot, cv2.COLOR_BGR2HSV)
        
        # Detect food (red objects)
        food_mask = cv2.inRange(hsv, 
                                self.food_color_range['lower'], 
                                self.food_color_range['upper'])
        food_contours, _ = cv2.findContours(food_mask, 
                                            cv2.RETR_EXTERNAL, 
                                            cv2.CHAIN_APPROX_SIMPLE)
        
        if food_contours:
            # Get largest red contour (assume it's the food)
            largest_food = max(food_contours, key=cv2.contourArea)
            M = cv2.moments(largest_food)
            if M['m00'] > 0:
                cx = int(M['m10'] / M['m00'])
                cy = int(M['m01'] / M['m00'])
                game_state['food_position'] = (cx, cy)
        
        # Detect snake (green objects)
        snake_mask = cv2.inRange(hsv, 
                                 self.snake_color_range['lower'], 
                                 self.snake_color_range['upper'])
        snake_contours, _ = cv2.findContours(snake_mask, 
                                             cv2.RETR_EXTERNAL, 
                                             cv2.CHAIN_APPROX_SIMPLE)
        
        if snake_contours:
            # Sort by area, largest is likely the head or main body
            snake_contours = sorted(snake_contours, 
                                   key=cv2.contourArea, 
                                   reverse=True)
            
            for cnt in snake_contours[:10]:  # Top 10 segments
                M = cv2.moments(cnt)
                if M['m00'] > 0:
                    cx = int(M['m10'] / M['m00'])
                    cy = int(M['m01'] / M['m00'])
                    game_state['snake_positions'].append((cx, cy))
            
            # Head is typically the first/largest segment
            if game_state['snake_positions']:
                game_state['snake_head'] = game_state['snake_positions'][0]
        
        # Detect game over (look for "Game Over" text or restart button)
        # Simple check: if screen is mostly dark or has specific color pattern
        gray = cv2.cvtColor(screenshot, cv2.COLOR_BGR2GRAY)
        avg_brightness = np.mean(gray)
        
        if avg_brightness < 30:  # Very dark screen might indicate game over
            game_state['game_over'] = True
        
        return game_state
    
    def decide_action(self, game_state):
        """
        Decide what action to take based on game state.
        
        Args:
            game_state: dict from analyze_game_state()
            
        Returns:
            dict with action decision
        """
        # Default action
        action = {
            'type': 'wait',
            'duration': 0.1,
            'reason': 'Analyzing situation'
        }
        
        # Check if game over
        if game_state.get('game_over'):
            return {
                'type': 'keyboard',
                'key': 'enter',
                'reason': 'Game over - restart game'
            }
        
        snake_head = game_state.get('snake_head')
        food_pos = game_state.get('food_position')
        
        if not snake_head:
            # Game not started or can't detect snake
            return {
                'type': 'keyboard',
                'key': 'enter',
                'reason': 'Start the game'
            }
        
        if not food_pos:
            # Can't see food, move cautiously
            return {
                'type': 'keyboard',
                'key': 'w',
                'reason': 'Cannot detect food, moving up'
            }
        
        # Calculate direction to food
        dx = food_pos[0] - snake_head[0]
        dy = food_pos[1] - snake_head[1]
        
        # Simple pathfinding: move towards food
        if abs(dx) > abs(dy):
            # Horizontal movement more important
            if dx > 0:
                action = {
                    'type': 'keyboard',
                    'key': 'd',
                    'reason': f'Moving right towards food at {food_pos}'
                }
            else:
                action = {
                    'type': 'keyboard',
                    'key': 'a',
                    'reason': f'Moving left towards food at {food_pos}'
                }
        else:
            # Vertical movement more important
            if dy > 0:
                action = {
                    'type': 'keyboard',
                    'key': 's',
                    'reason': f'Moving down towards food at {food_pos}'
                }
            else:
                action = {
                    'type': 'keyboard',
                    'key': 'w',
                    'reason': f'Moving up towards food at {food_pos}'
                }
        
        # Avoid reversing direction (game rule in snake)
        if self.last_direction:
            opposite_keys = {'w': 's', 's': 'w', 'a': 'd', 'd': 'a'}
            if action['key'] == opposite_keys.get(self.last_direction):
                # Would reverse, pick alternate direction
                if abs(dx) > abs(dy):
                    # Try vertical instead
                    action['key'] = 'w' if dy < 0 else 's'
                    action['reason'] = 'Avoiding reverse, moving vertically'
                else:
                    # Try horizontal instead
                    action['key'] = 'd' if dx > 0 else 'a'
                    action['reason'] = 'Avoiding reverse, moving horizontally'
        
        # Store current direction
        self.last_direction = action.get('key')
        
        return action
    
    def detect_resources(self, screenshot):
        """
        Detect game resources like score, lives, etc.
        
        This could use OCR (tesseract) to read text from screen.
        For now, returns placeholder.
        """
        return {
            'score': 0,  # Could use OCR here
            'lives': 3,
            'level': 1
        }


# Example usage (this is what the bot executor does):
if __name__ == "__main__":
    bot = BotLogic()
    
    # Simulate game loop
    import mss
    
    with mss.mss() as sct:
        monitor = {"top": 0, "left": 0, "width": 800, "height": 600}
        
        while True:
            # Capture screenshot
            screenshot = np.array(sct.grab(monitor))
            screenshot = cv2.cvtColor(screenshot, cv2.COLOR_BGRA2BGR)
            
            # Analyze game
            game_state = bot.analyze_game_state(screenshot)
            print(f"Game State: {game_state}")
            
            # Decide action
            action = bot.decide_action(game_state)
            print(f"Action: {action}")
            
            # Execute action would happen here
            # keyboard.press(action['key'])
            
            import time
            time.sleep(0.5)
