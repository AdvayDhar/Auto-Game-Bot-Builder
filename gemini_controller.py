import google.generativeai as genai
import json
import time
from typing import List, Dict, Any

class GeminiController:
    def __init__(self, api_key: str, game_name: str):
        genai.configure(api_key=api_key)
        
        # Use Gemini 2.5 Flash (latest free tier model)
        self.model = genai.GenerativeModel('gemini-2.5-flash')
        
        self.game_name = game_name
        self.config = {
            'controls': {},
            'resources': {},
            'triggers': {},
            'game_state': {},
            'skeleton_bot': {},
            'bot_code': None  # Generated Python bot code
        }
        
        self.conversation_history = []
        self.api_call_count = 0
        self.max_calls_per_minute = 15  # Free tier limit
        self.last_call_time = 0
        
    def rate_limit_check(self):
        """Ensure we don't exceed API rate limits"""
        current_time = time.time()
        time_since_last = current_time - self.last_call_time
        
        if time_since_last < 4:  # 4 seconds between calls to be safe
            sleep_time = 4 - time_since_last
            print(f"Rate limiting: sleeping for {sleep_time:.2f} seconds")
            time.sleep(sleep_time)
        
        self.last_call_time = time.time()
        self.api_call_count += 1
        
    def call_gemini(self, prompt: str, image_data: str = None, images: List[str] = None) -> str:
        """Make API call to Gemini with rate limiting"""
        self.rate_limit_check()
        
        print("\n" + "="*80)
        print("PROMPT TO GEMINI:")
        print("="*80)
        print(prompt)
        print("="*80)
        
        try:
            if images:
                # Multiple images (video frames)
                content_parts = [prompt]
                for img_b64 in images[:10]:  # Limit to 10 frames max
                    content_parts.append({
                        'mime_type': 'image/jpeg',
                        'data': img_b64
                    })
                response = self.model.generate_content(content_parts)
            elif image_data:
                # Single image
                response = self.model.generate_content([
                    prompt,
                    {
                        'mime_type': 'image/jpeg',
                        'data': image_data
                    }
                ])
            else:
                # Text only
                response = self.model.generate_content(prompt)
            
            result = response.text
            
            print("\n" + "="*80)
            print("GEMINI RESPONSE:")
            print("="*80)
            print(result)
            print("="*80 + "\n")
            
            return result
            
        except Exception as e:
            print(f"ERROR in Gemini API call: {str(e)}")
            return f"ERROR: {str(e)}"
    
    def initialize_skeleton_bot(self) -> Dict[str, Any]:
        """Create initial bot skeleton with common patterns"""
        prompt = f"""You are building a bot for the game: {self.game_name}

Create a skeleton bot configuration with these components. Return ONLY valid JSON, no explanations:

{{
  "controls": {{
    "available_keys": ["w", "a", "s", "d", "space", "enter", "mouse_left", "mouse_right"],
    "mappings": {{}},
    "description": "what each control does"
  }},
  "common_patterns": {{
    "game_not_started": {{
      "detection": "how to detect game hasn't started",
      "action": "what to do (usually click start button)"
    }},
    "game_over": {{
      "detection": "how to detect game over",
      "action": "what to do (restart, etc)"
    }},
    "pause_menu": {{
      "detection": "how to detect pause menu",
      "action": "what to do"
    }}
  }},
  "trigger_strategy": {{
    "screenshot_interval_seconds": 5,
    "video_triggers": ["list of events that need video capture"],
    "screenshot_triggers": ["list of events that need screenshots"],
    "data_to_include": ["score", "time", "health", "etc"]
  }},
  "game_type": "fast_paced or turn_based",
  "initial_resources": ["list of resources to track like health, score, items"]
}}"""

        response = self.call_gemini(prompt)
        
        try:
            # Extract JSON from response
            json_start = response.find('{')
            json_end = response.rfind('}') + 1
            json_str = response[json_start:json_end]
            config = json.loads(json_str)
            
            self.config.update(config)
            return config
        except:
            print("Failed to parse skeleton bot JSON, using defaults")
            return self.get_default_skeleton()
    
    def get_default_skeleton(self):
        """Fallback skeleton if Gemini fails"""
        return {
            "controls": {
                "available_keys": ["w", "a", "s", "d", "space", "enter", "mouse_left"],
                "mappings": {},
                "description": "Basic keyboard and mouse controls"
            },
            "common_patterns": {
                "game_not_started": {
                    "detection": "Look for 'Start' or 'Play' button",
                    "action": "Click on start button"
                },
                "game_over": {
                    "detection": "Look for 'Game Over' text",
                    "action": "Press Enter or click Restart"
                }
            },
            "trigger_strategy": {
                "screenshot_interval_seconds": 5,
                "video_triggers": ["death", "level_complete", "boss_fight"],
                "screenshot_triggers": ["menu_appear", "high_score", "new_resource"],
                "data_to_include": ["score", "time"]
            },
            "game_type": "fast_paced",
            "initial_resources": ["score", "health"]
        }
    
    def analyze_tutorial(self, tutorial_images: List[str]) -> Dict:
        """Analyze tutorial or gameplay to learn mechanics"""
        prompt = f"""Analyze these tutorial/gameplay images for {self.game_name}.

Identify:
1. Main objective
2. Controls and their effects
3. Resources (score, health, items, enemies)
4. Win/loss conditions
5. Special mechanics

Return ONLY valid JSON:
{{
  "objective": "main goal",
  "controls_observed": {{"key": "effect"}},
  "resources": [{{"name": "resource", "description": "what it does"}}],
  "mechanics": ["list of game mechanics"],
  "recommendations": "bot strategy recommendations"
}}"""

        response = self.call_gemini(prompt, images=tutorial_images)
        
        try:
            json_start = response.find('{')
            json_end = response.rfind('}') + 1
            json_str = response[json_start:json_end]
            return json.loads(json_str)
        except:
            return {"error": "Failed to parse tutorial analysis"}
    
    def analyze_gameplay_video(self, video_frames: List[str], context: Dict) -> Dict:
        """Analyze gameplay video to improve bot"""
        prompt = f"""Analyze this {len(video_frames)}-frame gameplay sequence for {self.game_name}.

Current bot config:
{json.dumps(self.config, indent=2)}

Context: {json.dumps(context, indent=2)}

Identify:
1. What went wrong (if bot died/failed)
2. New resources or mechanics observed
3. Recommended bot behavior changes
4. New triggers to add

Return ONLY valid JSON:
{{
  "observations": ["list of observations"],
  "new_resources": [{{"name": "resource", "detection_method": "how to detect"}}],
  "behavior_updates": [{{"situation": "when", "action": "what to do"}}],
  "config_changes": {{"section": {{"key": "value"}}}},
  "new_triggers": ["triggers to add"]
}}"""

        response = self.call_gemini(prompt, images=video_frames)
        
        try:
            json_start = response.find('{')
            json_end = response.rfind('}') + 1
            json_str = response[json_start:json_end]
            return json.loads(json_str)
        except:
            return {"error": "Failed to parse video analysis"}
    
    def analyze_screenshot(self, screenshot: str, context: Dict) -> Dict:
        """Analyze single screenshot for decision making"""
        prompt = f"""Analyze this game screenshot for {self.game_name}.

Current config:
{json.dumps(self.config, indent=2)}

Context: {json.dumps(context, indent=2)}

Determine:
1. Current game state
2. Resources visible (health, score, items)
3. Immediate threats/opportunities
4. Recommended next action

Return ONLY valid JSON:
{{
  "game_state": "playing/paused/game_over/menu",
  "resources_detected": {{"resource": "value"}},
  "threats": ["list of threats"],
  "opportunities": ["list of opportunities"],
  "recommended_action": {{"type": "keyboard/mouse", "key": "which key", "reason": "why"}}
}}"""

        response = self.call_gemini(prompt, image_data=screenshot)
        
        try:
            json_start = response.find('{')
            json_end = response.rfind('}') + 1
            json_str = response[json_start:json_end]
            return json.loads(json_str)
        except:
            return {"recommended_action": {"type": "wait", "reason": "analysis failed"}}
    
    def should_take_screenshot(self, last_screenshot_time: float, context: Dict) -> bool:
        """Determine if screenshot should be taken based on triggers"""
        interval = self.config.get('trigger_strategy', {}).get('screenshot_interval_seconds', 5)
        
        if time.time() - last_screenshot_time >= interval:
            return True
        
        # Check for special triggers
        screenshot_triggers = self.config.get('trigger_strategy', {}).get('screenshot_triggers', [])
        
        for trigger in screenshot_triggers:
            if trigger in context.get('recent_events', []):
                return True
        
        return False
    
    def should_take_video(self, context: Dict) -> bool:
        """Determine if video should be captured"""
        video_triggers = self.config.get('trigger_strategy', {}).get('video_triggers', [])
        
        for trigger in video_triggers:
            if trigger in context.get('recent_events', []):
                return True
        
        return False
    
    def update_config(self, updates: Dict):
        """Update bot configuration based on learning"""
        for section, changes in updates.items():
            if section in self.config:
                if isinstance(self.config[section], dict) and isinstance(changes, dict):
                    self.config[section].update(changes)
                else:
                    self.config[section] = changes
        
        print("CONFIG UPDATED:")
        print(json.dumps(self.config, indent=2))
    
    def get_config(self) -> Dict:
        """Get current bot configuration"""
        return self.config.copy()
    
    def generate_bot_code(self, screenshot: str) -> str:
        """Generate actual Python bot code based on game analysis"""
        prompt = f"""Analyze this screenshot of {self.game_name} and generate a complete Python bot script.

Current config:
{json.dumps(self.config, indent=2)}

Generate ONLY Python code with NO explanations, markdown, or preambles.

The code should:
1. Define a BotLogic class with these methods:
   - analyze_game_state(screenshot_array) -> dict
   - decide_action(game_state) -> dict
   - detect_resources(screenshot_array) -> dict
2. Use OpenCV for image analysis
3. Return action decisions as {{"type": "keyboard/mouse", "key": "...", "reason": "..."}}
4. Include resource detection (score, health, enemies, collectibles)
5. Include threat detection and avoidance
6. Be game-specific for {self.game_name}

Start directly with imports, no text before code:"""

        response = self.call_gemini(prompt, image_data=screenshot)
        
        # Extract Python code from response
        code = self._extract_code(response)
        self.config['bot_code'] = code
        
        return code
    
    def _extract_code(self, response: str) -> str:
        """Extract Python code from Gemini response"""
        # Remove markdown code blocks
        if '```python' in response:
            start = response.find('```python') + 9
            end = response.rfind('```')
            code = response[start:end].strip()
        elif '```' in response:
            start = response.find('```') + 3
            end = response.rfind('```')
            code = response[start:end].strip()
        else:
            # No markdown, assume entire response is code
            code = response.strip()
        
        return code
