import cv2
import numpy as np
import mss
import time
from collections import deque
import base64
import io
from PIL import Image
import threading

class ScreenCapture:
    def __init__(self, top_left, bottom_right):
        self.top_left = top_left
        self.bottom_right = bottom_right
        self.width = bottom_right[0] - top_left[0]
        self.height = bottom_right[1] - top_left[1]
        
        self.monitor = {
            "top": top_left[1],
            "left": top_left[0],
            "width": self.width,
            "height": self.height
        }
        
        # Thread-local storage for MSS instances (fixes Windows threading issue)
        self._thread_local = threading.local()
        
        # Video buffer for last N seconds
        self.video_buffer_seconds = 5
        self.fps = 10  # Capture 10 frames per second
        self.video_buffer = deque(maxlen=self.video_buffer_seconds * self.fps)
        
        # Last screenshot
        self.last_screenshot = None
        self.last_screenshot_time = 0
    
    def _get_sct(self):
        """Get thread-local MSS instance"""
        if not hasattr(self._thread_local, 'sct'):
            self._thread_local.sct = mss.mss()
        return self._thread_local.sct
    
    def capture_screenshot(self):
        """Capture current screenshot as numpy array"""
        sct = self._get_sct()
        screenshot = sct.grab(self.monitor)
        img = np.array(screenshot)
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        self.last_screenshot = img
        self.last_screenshot_time = time.time()
        return img
    
    def get_screenshot_base64(self, img=None):
        """Convert screenshot to base64 for API transmission"""
        if img is None:
            img = self.capture_screenshot()
        
        # Convert BGR to RGB
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Convert to PIL Image
        pil_img = Image.fromarray(img_rgb)
        
        # Save to buffer
        buffer = io.BytesIO()
        pil_img.save(buffer, format="JPEG", quality=85)
        buffer.seek(0)
        
        # Encode to base64
        img_base64 = base64.b64encode(buffer.read()).decode('utf-8')
        return img_base64
    
    def add_to_video_buffer(self, frame):
        """Add frame to rolling video buffer"""
        self.video_buffer.append(frame.copy())
    
    def get_video_buffer_base64(self, duration_seconds=5):
        """Get last N seconds of video as base64 encoded frames"""
        num_frames = min(duration_seconds * self.fps, len(self.video_buffer))
        
        if num_frames == 0:
            return []
        
        # Get evenly spaced frames from buffer
        indices = np.linspace(0, len(self.video_buffer)-1, num_frames, dtype=int)
        frames = [self.video_buffer[i] for i in indices]
        
        # Convert frames to base64
        base64_frames = []
        for frame in frames:
            b64 = self.get_screenshot_base64(frame)
            base64_frames.append(b64)
        
        return base64_frames
    
    def detect_change(self, threshold=0.3):
        """Detect significant change in screen (for trigger detection)"""
        if self.last_screenshot is None:
            return False
        
        current = self.capture_screenshot()
        
        # Calculate difference
        diff = cv2.absdiff(self.last_screenshot, current)
        diff_gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
        
        # Calculate percentage of changed pixels
        changed_pixels = np.count_nonzero(diff_gray > 30)
        total_pixels = diff_gray.size
        change_ratio = changed_pixels / total_pixels
        
        return change_ratio > threshold
    
    def detect_color_region(self, color_lower, color_upper):
        """Detect presence of specific color region (for resource detection)"""
        img = self.capture_screenshot()
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        
        mask = cv2.inRange(hsv, color_lower, color_upper)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        regions = []
        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area > 10:  # Minimum area threshold
                x, y, w, h = cv2.boundingRect(cnt)
                regions.append({
                    'x': x,
                    'y': y,
                    'width': w,
                    'height': h,
                    'area': area
                })
        
        return regions
    
    def save_screenshot(self, filepath):
        """Save current screenshot to file"""
        img = self.capture_screenshot()
        cv2.imwrite(filepath, img)
        return filepath
    
    def get_region_crop(self, x, y, width, height):
        """Get cropped region of screen"""
        img = self.capture_screenshot()
        crop = img[y:y+height, x:x+width]
        return crop
