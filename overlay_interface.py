import tkinter as tk
from tkinter import ttk
from pynput import mouse, keyboard
import threading

class OverlayInterface:
    def __init__(self, on_frame_selected_callback, on_start_callback):
        self.root = tk.Tk()
        self.root.title("AI Game Bot Builder")
        self.root.configure(bg="#FFD700")
        
        # Make window always on top
        self.root.attributes('-topmost', True)
        
        # Callbacks
        self.on_frame_selected = on_frame_selected_callback
        self.on_start = on_start_callback
        
        # Frame selection state
        self.top_left = None
        self.bottom_right = None
        self.selecting = False
        self.listener = None
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame with yellow border
        main_frame = tk.Frame(self.root, bg="#FFD700", padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title = tk.Label(main_frame, text="🎮 AI Game Bot Builder", 
                        font=("Arial", 18, "bold"), bg="#FFD700", fg="#000000")
        title.pack(pady=(0, 20))
        
        # Instructions label
        self.instruction_label = tk.Label(main_frame, 
                                         text="Step 1: Select frame boundaries",
                                         font=("Arial", 12), bg="#FFD700", fg="#000000",
                                         wraplength=400, justify=tk.LEFT)
        self.instruction_label.pack(pady=10, anchor='w')
        
        # Current instruction box
        instruction_frame = tk.Frame(main_frame, bg="#FFFFFF", relief=tk.SOLID, borderwidth=2)
        instruction_frame.pack(fill=tk.X, pady=10)
        
        self.current_instruction = tk.Label(instruction_frame, 
                                           text="Click 'Select Top-Left' then click on the upper-left corner of the game window, then press ENTER",
                                           font=("Arial", 10), bg="#FFFFFF", fg="#000000",
                                           wraplength=400, justify=tk.LEFT, padx=10, pady=10)
        self.current_instruction.pack()
        
        # Frame selection buttons
        button_frame = tk.Frame(main_frame, bg="#FFD700")
        button_frame.pack(pady=10, fill=tk.X)
        
        self.top_left_btn = tk.Button(button_frame, text="Select Top-Left Corner",
                                      command=self.select_top_left,
                                      font=("Arial", 11, "bold"), bg="#4CAF50", fg="white",
                                      padx=15, pady=8, relief=tk.RAISED, cursor="hand2")
        self.top_left_btn.pack(side=tk.LEFT, padx=5)
        
        self.bottom_right_btn = tk.Button(button_frame, text="Select Bottom-Right Corner",
                                         command=self.select_bottom_right,
                                         font=("Arial", 11, "bold"), bg="#2196F3", fg="white",
                                         padx=15, pady=8, relief=tk.RAISED, cursor="hand2",
                                         state=tk.DISABLED)
        self.bottom_right_btn.pack(side=tk.LEFT, padx=5)
        
        # Status labels
        self.top_left_status = tk.Label(main_frame, text="Top-Left: Not selected",
                                       font=("Arial", 9), bg="#FFD700", fg="#000000")
        self.top_left_status.pack(anchor='w', padx=5)
        
        self.bottom_right_status = tk.Label(main_frame, text="Bottom-Right: Not selected",
                                           font=("Arial", 9), bg="#FFD700", fg="#000000")
        self.bottom_right_status.pack(anchor='w', padx=5)
        
        # Separator
        separator = tk.Frame(main_frame, height=2, bg="#000000")
        separator.pack(fill=tk.X, pady=20)
        
        # Game name input
        game_frame = tk.Frame(main_frame, bg="#FFD700")
        game_frame.pack(fill=tk.X, pady=10)
        
        game_label = tk.Label(game_frame, text="Game Name:", 
                             font=("Arial", 11, "bold"), bg="#FFD700", fg="#000000")
        game_label.pack(anchor='w')
        
        self.game_name_entry = tk.Entry(game_frame, font=("Arial", 11), width=40)
        self.game_name_entry.pack(fill=tk.X, pady=5)
        
        # API Key input
        api_frame = tk.Frame(main_frame, bg="#FFD700")
        api_frame.pack(fill=tk.X, pady=10)
        
        api_label = tk.Label(api_frame, text="Gemini API Key:", 
                            font=("Arial", 11, "bold"), bg="#FFD700", fg="#000000")
        api_label.pack(anchor='w')
        
        self.api_key_entry = tk.Entry(api_frame, font=("Arial", 11), width=40, show="*")
        self.api_key_entry.pack(fill=tk.X, pady=5)
        
        # Start button
        self.start_btn = tk.Button(main_frame, text="▶ START BOT",
                                   command=self.start_bot,
                                   font=("Arial", 14, "bold"), bg="#FF5722", fg="white",
                                   padx=30, pady=12, relief=tk.RAISED, cursor="hand2",
                                   state=tk.DISABLED)
        self.start_btn.pack(pady=20)
        
        # Console output
        console_label = tk.Label(main_frame, text="Console Output:", 
                                font=("Arial", 10, "bold"), bg="#FFD700", fg="#000000")
        console_label.pack(anchor='w', pady=(10, 5))
        
        self.console = tk.Text(main_frame, height=10, font=("Courier", 9), 
                              bg="#1E1E1E", fg="#00FF00", insertbackground="white")
        self.console.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar for console
        scrollbar = tk.Scrollbar(self.console)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.console.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.console.yview)
        
    def log(self, message):
        self.console.insert(tk.END, message + "\n")
        self.console.see(tk.END)
        print(message)
        
    def select_top_left(self):
        self.selecting = True
        self.current_instruction.config(
            text="Click on the upper-left corner of the game window, then press ENTER"
        )
        self.log("Waiting for top-left corner selection...")
        self.root.attributes('-alpha', 0.3)  # Make window semi-transparent
        
        # Start listening for mouse click and enter key
        self.start_listener('top_left')
        
    def select_bottom_right(self):
        self.selecting = True
        self.current_instruction.config(
            text="Click on the bottom-right corner of the game window, then press ENTER"
        )
        self.log("Waiting for bottom-right corner selection...")
        self.root.attributes('-alpha', 0.3)
        
        self.start_listener('bottom_right')
        
    def start_listener(self, corner_type):
        self.current_click = None
        
        def on_click(x, y, button, pressed):
            if pressed:
                self.current_click = (x, y)
                self.log(f"Click detected at ({x}, {y})")
                return False  # Stop listener
        
        def on_key_press(key):
            try:
                if key == keyboard.Key.enter and self.current_click:
                    if corner_type == 'top_left':
                        self.top_left = self.current_click
                        self.top_left_status.config(text=f"Top-Left: {self.top_left}")
                        self.log(f"Top-left corner set to {self.top_left}")
                        self.bottom_right_btn.config(state=tk.NORMAL)
                        self.current_instruction.config(
                            text="Now click 'Select Bottom-Right' and repeat the process"
                        )
                    else:
                        self.bottom_right = self.current_click
                        self.bottom_right_status.config(text=f"Bottom-Right: {self.bottom_right}")
                        self.log(f"Bottom-right corner set to {self.bottom_right}")
                        self.on_frame_selected(self.top_left, self.bottom_right)
                        self.start_btn.config(state=tk.NORMAL)
                        self.current_instruction.config(
                            text="Frame selected! Enter game name and API key, then click START"
                        )
                    
                    self.root.attributes('-alpha', 1.0)
                    self.selecting = False
                    return False  # Stop listener
            except AttributeError:
                pass
        
        # Start listeners in a separate thread
        def listen():
            with mouse.Listener(on_click=on_click) as m_listener:
                m_listener.join()
            
            with keyboard.Listener(on_press=on_key_press) as k_listener:
                k_listener.join()
        
        listener_thread = threading.Thread(target=listen, daemon=True)
        listener_thread.start()
        
    def start_bot(self):
        game_name = self.game_name_entry.get().strip()
        api_key = self.api_key_entry.get().strip()
        
        if not game_name:
            self.log("ERROR: Please enter a game name")
            return
        
        if not api_key:
            self.log("ERROR: Please enter your Gemini API key")
            return
        
        self.log(f"Starting bot for '{game_name}'...")
        self.on_start(game_name, api_key)
        
    def run(self):
        self.root.mainloop()
