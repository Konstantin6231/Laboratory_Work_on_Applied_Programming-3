import tkinter as tk
from tkinter import ttk
from colors import get_color

class SettingsView:
    
    def __init__(self, parent, controller, settings_vars):
        self.parent = parent
        self.controller = controller
        self.settings_vars = settings_vars
        self.window = None
    
    def show(self):
        if self.window and self.window.winfo_exists():
            self.window.lift()
            return
        
        self.window = tk.Toplevel(self.parent)
        self.window.title("Настройки теста")
        self.window.geometry("500x500")
        self.window.configure(bg=get_color('bg'))
        self.window.transient(self.parent)
        self.window.grab_set()
        
        self.window.protocol("WM_DELETE_WINDOW", self.close_window)
        
        self.center_window()
        self.create_widgets()
    
    def close_window(self):
        if self.window:
            self.window.destroy()
            self.window = None
    
    def center_window(self):
        self.window.update_idletasks()
        x = self.parent.winfo_x() + (self.parent.winfo_width() - self.window.winfo_width()) // 2
        y = self.parent.winfo_y() + (self.parent.winfo_height() - self.window.winfo_height()) // 2
        self.window.geometry(f"+{x}+{y}")
    
    def create_widgets(self):
        title_label = tk.Label(
            self.window,
            text="НАСТРОЙКИ ТЕСТА",
            font=('Arial', 20, 'bold'),
            fg=get_color('primary'),
            bg=get_color('bg'),
            pady=20
        )
        title_label.pack()
        
        self.create_scrollable_content()
    
    def create_scrollable_content(self):
        settings_canvas = tk.Canvas(self.window, bg=get_color('bg'), highlightthickness=0)
        settings_scrollbar = ttk.Scrollbar(self.window, orient="vertical", command=settings_canvas.yview)
        settings_content = tk.Frame(settings_canvas, bg=get_color('bg'))
        
        settings_canvas.configure(yscrollcommand=settings_scrollbar.set)
        
        settings_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        settings_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        settings_canvas.create_window((0, 0), window=settings_content, anchor="nw")
        
        def configure_scrollregion(event):
            settings_canvas.configure(scrollregion=settings_canvas.bbox("all"))
        
        settings_content.bind("<Configure>", configure_scrollregion)
        
        self.add_settings(settings_content)
        
        self.add_settings_info(settings_content)
        
        self.add_buttons(settings_content)
        
        def on_mousewheel(event):
            settings_canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")
        
        settings_canvas.bind_all("<MouseWheel>", on_mousewheel)
    
    def add_settings(self, parent):
        settings_padding = 20
        
        self.create_slider_setting(
            parent,
            "Количество чисел в последовательности:",
            self.settings_vars['sequence_length'],
            2, 10,
            settings_padding
        )
        
        self.create_slider_setting(
            parent,
            "Цифр в каждом числе:",
            self.settings_vars['digits_per_number'],
            1, 5,
            settings_padding
        )
        
        self.create_slider_setting(
            parent,
            "Время показа каждого числа (секунды):",
            self.settings_vars['display_time'],
            1, 10,
            settings_padding
        )
        
        self.create_slider_setting(
            parent,
            "Пауза между числами (секунды):",
            self.settings_vars['pause_time'],
            0, 3,
            settings_padding
        )
    
    def create_slider_setting(self, parent, label_text, variable, from_, to, padding):
        frame = tk.Frame(parent, bg=get_color('bg'))
        frame.pack(fill=tk.X, pady=padding, padx=padding)
        
        label = tk.Label(
            frame,
            text=label_text,
            font=('Arial', 11),
            fg=get_color('dark'),
            bg=get_color('bg'),
            justify=tk.LEFT,
            wraplength=400
        )
        label.pack(anchor=tk.W, pady=(0, 5))
        
        slider_frame = tk.Frame(frame, bg=get_color('bg'))
        slider_frame.pack(fill=tk.X)
        
        slider = tk.Scale(
            slider_frame,
            from_=from_,
            to=to,
            variable=variable,
            orient=tk.HORIZONTAL,
            length=300,
            bg=get_color('bg'),
            fg=get_color('dark'),
            highlightthickness=0
        )
        slider.pack(side=tk.LEFT)
        
        value_label = tk.Label(
            slider_frame,
            textvariable=variable,
            font=('Arial', 12, 'bold'),
            width=3,
            bg=get_color('bg'),
            fg=get_color('primary')
        )
        value_label.pack(side=tk.LEFT, padx=10)
    
    def add_settings_info(self, parent):
        info_frame = tk.Frame(parent, bg=get_color('light'), relief=tk.RIDGE, bd=2)
        info_frame.pack(pady=20, padx=20, fill=tk.X)
        
        def update_info():
            total_numbers = self.settings_vars['sequence_length'].get()
            digits_per = self.settings_vars['digits_per_number'].get()
            total_digits = total_numbers * digits_per
            total_time = (self.settings_vars['display_time'].get() + 
                         self.settings_vars['pause_time'].get()) * total_numbers
            
            info_text = (
                f"При текущих настройках:\n"
                f"• Будет показано {total_numbers} чисел\n"
                f"• Каждое число из {digits_per} цифр\n"
                f"• Всего нужно запомнить {total_digits} цифр\n"
                f"• Общее время теста: {total_time} секунд"
            )
            
            info_label.config(text=info_text)
        
        info_label = tk.Label(
            info_frame,
            text="",
            font=('Arial', 11),
            fg=get_color('dark'),
            bg=get_color('light'),
            justify=tk.LEFT,
            pady=10,
            padx=10
        )
        info_label.pack()
        
        update_info()
        
        for var in self.settings_vars.values():
            var.trace('w', lambda *args: update_info())
    
    def add_buttons(self, parent):
        button_frame = tk.Frame(parent, bg=get_color('bg'))
        button_frame.pack(pady=20)
        
        save_button = tk.Button(
            button_frame,
            text="СОХРАНИТЬ",
            command=self.close_window,
            font=('Arial', 12, 'bold'),
            bg=get_color('success'),
            fg='white',
            width=15,
            height=2,
            bd=0,
            cursor='hand2'
        )
        save_button.pack(side=tk.LEFT, padx=5)
        
        default_button = tk.Button(
            button_frame,
            text="ПО УМОЛЧАНИЮ",
            command=self.controller.restore_default_settings,
            font=('Arial', 12, 'bold'),
            bg=get_color('secondary'),
            fg='white',
            width=15,
            height=2,
            bd=0,
            cursor='hand2'
        )
        default_button.pack(side=tk.LEFT, padx=5)