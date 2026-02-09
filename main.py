import tkinter as tk
from tkinter import ttk
import threading
from overlay_interface import OverlayInterface
from screen_capture import ScreenCapture
from gemini_controller import GeminiController
from bot_executor import BotExecutor

class GameBotBuilder:
    def __init__(self):
        self.overlay = None
        self.screen_capture = None
        self.gemini_controller = None
        self.bot_executor = None
        
    def run(self):
        self.overlay = OverlayInterface(self.on_frame_selected, self.on_start_bot)
        self.overlay.run()
    
    def on_frame_selected(self, top_left, bottom_right):
        print(f"Frame selected: {top_left} to {bottom_right}")
        self.screen_capture = ScreenCapture(top_left, bottom_right)
        
    def on_start_bot(self, game_name, api_key):
        if not self.screen_capture:
            print("ERROR: Frame not selected")
            return
        
        print(f"Starting bot for game: {game_name}")
        self.gemini_controller = GeminiController(api_key, game_name)
        self.bot_executor = BotExecutor(self.screen_capture, self.gemini_controller)
        
        # Start bot in separate thread
        bot_thread = threading.Thread(target=self.bot_executor.run, daemon=True)
        bot_thread.start()

if __name__ == "__main__":
    app = GameBotBuilder()
    app.run()
