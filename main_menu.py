import tkinter as tk
from colors import get_color

class MainMenuView:
    
    def __init__(self, parent, controller):
        self.parent = parent
        self.controller = controller
        self.frame = None
        self.create_widgets()
    
    def create_widgets(self):
        self.frame = tk.Frame(self.parent, bg=get_color('bg'))
        
        self.main_title = tk.Label(
            self.frame,
            text="ТРЕНАЖЕР ПАМЯТИ ЧИСЕЛ",
            font=('Arial', 36, 'bold'),
            fg=get_color('primary'),
            bg=get_color('bg')
        )
        self.main_title.pack(pady=(40, 20))
        
        subtitle_label = tk.Label(
            self.frame,
            text="Тренируйте память, запоминая последовательности чисел",
            font=('Arial', 16),
            fg=get_color('dark'),
            bg=get_color('bg'),
            wraplength=600
        )
        subtitle_label.pack(pady=(0, 60))
        
        button_container = tk.Frame(self.frame, bg=get_color('bg'))
        button_container.pack(pady=20)
        
        button_style = {
            'font': ('Arial', 18, 'bold'),
            'width': 25,
            'height': 2,
            'bd': 0,
            'cursor': 'hand2',
            'relief': tk.RAISED,
            'borderwidth': 3
        }
        
        self.start_button = tk.Button(
            button_container,
            text="НАЧАТЬ ТЕСТ",
            command=self.controller.start_test,
            bg=get_color('secondary'),
            fg='white',
            activebackground='#2980b9',
            activeforeground='white',
            **button_style
        )
        self.start_button.grid(row=0, column=0, pady=15, padx=20, sticky="ew")
        
        self.settings_button = tk.Button(
            button_container,
            text="НАСТРОЙКИ",
            command=self.controller.show_settings,
            bg=get_color('primary'),
            fg='white',
            activebackground='#1a252f',
            activeforeground='white',
            **button_style
        )
        self.settings_button.grid(row=1, column=0, pady=15, padx=20, sticky="ew")
        
        self.exit_button = tk.Button(
            button_container,
            text="ВЫЙТИ",
            command=self.controller.exit_app,
            bg=get_color('accent'),
            fg='white',
            activebackground='#c0392b',
            activeforeground='white',
            **button_style
        )
        self.exit_button.grid(row=2, column=0, pady=15, padx=20, sticky="ew")
        
        button_container.columnconfigure(0, weight=1)
        
        stats_frame = tk.Frame(self.frame, bg=get_color('light'), relief=tk.RAISED, bd=2)
        stats_frame.pack(pady=(60, 40), padx=100, fill=tk.X)
        
        self.stats_label = tk.Label(
            stats_frame,
            text="Статистика: 0 тестов | 0% успеха | Лучший результат: 0 чисел",
            font=('Arial', 14),
            fg=get_color('dark'),
            bg=get_color('light'),
            pady=15
        )
        self.stats_label.pack()
        
    
    def get_frame(self):
        return self.frame
    
    def update_stats(self, stats_text):
        self.stats_label.config(text=stats_text)