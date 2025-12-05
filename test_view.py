import tkinter as tk
from tkinter import ttk
from colors import get_color

class TestView:
    def __init__(self, parent, controller):
        self.parent = parent
        self.controller = controller
        self.frame = None
        self.create_widgets()
    
    def create_widgets(self):
        self.frame = tk.Frame(self.parent, bg=get_color('bg'))
        
        top_frame = tk.Frame(self.frame, bg=get_color('primary'))
        top_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.back_button = tk.Button(
            top_frame,
            text="← Назад в меню",
            command=self.controller.show_main_menu,
            font=('Arial', 12, 'bold'),
            bg=get_color('primary'),
            fg='white',
            bd=0,
            cursor='hand2',
            activebackground=get_color('dark'),
            activeforeground='white'
        )
        self.back_button.pack(side=tk.LEFT, padx=20, pady=10)
        
        self.progress_label = tk.Label(
            top_frame,
            text="Подготовка к тесту...",
            font=('Arial', 12),
            fg='white',
            bg=get_color('primary')
        )
        self.progress_label.pack(side=tk.RIGHT, padx=20, pady=10)
        
        self.create_main_content()
    
    def create_main_content(self):
        content_container = tk.Frame(self.frame, bg=get_color('bg'))
        content_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        left_panel = tk.Frame(content_container, bg=get_color('bg'))
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.create_number_display(left_panel)
        
        right_panel = tk.Frame(content_container, bg=get_color('bg'))
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        self.create_input_section(right_panel)
        self.create_results_section(right_panel)
    
    def create_number_display(self, parent):
        number_display_frame = tk.Frame(parent, bg='white', relief=tk.RIDGE, bd=4)
        number_display_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        self.number_label = tk.Label(
            number_display_frame,
            text="",
            font=('Arial', 72, 'bold'),
            fg=get_color('primary'),
            bg='white',
            wraplength=400
        )
        self.number_label.pack(expand=True, padx=20, pady=40)
        
        self.number_info_label = tk.Label(
            parent,
            text="Число появится при начале теста",
            font=('Arial', 14),
            fg=get_color('dark'),
            bg=get_color('bg'),
            wraplength=400
        )
        self.number_info_label.pack(pady=(0, 20))
    
    def create_input_section(self, parent):
        input_frame = tk.LabelFrame(
            parent,
            text="ВВОД ПОСЛЕДОВАТЕЛЬНОСТИ",
            font=('Arial', 14, 'bold'),
            fg=get_color('primary'),
            bg=get_color('bg'),
            labelanchor='n'
        )
        input_frame.pack(fill=tk.X, pady=(0, 20))
        
        input_instruction = tk.Label(
            input_frame,
            text="Введите все числа в том порядке, в котором они появлялись (через пробел):",
            font=('Arial', 11),
            fg=get_color('dark'),
            bg=get_color('bg'),
            wraplength=400,
            justify=tk.LEFT
        )
        input_instruction.pack(anchor=tk.W, padx=15, pady=(15, 10))
        
        self.input_entry = tk.Text(
            input_frame,
            font=('Arial', 16),
            height=4,
            wrap=tk.WORD,
            bg='white',
            fg=get_color('dark'),
            bd=2,
            relief=tk.SUNKEN
        )
        self.input_entry.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        self.input_entry.config(state='disabled')
        
        button_frame = tk.Frame(parent, bg=get_color('bg'))
        button_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.check_button = tk.Button(
            button_frame,
            text="ПРОВЕРИТЬ ОТВЕТ",
            command=self.controller.check_answer,
            font=('Arial', 14, 'bold'),
            bg=get_color('success'),
            fg='white',
            height=2,
            bd=0,
            cursor='hand2',
            state='disabled'
        )
        self.check_button.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        self.restart_button = tk.Button(
            button_frame,
            text="НАЧАТЬ ЗАНОВО",
            command=self.controller.start_test,
            font=('Arial', 14, 'bold'),
            bg=get_color('warning'),
            fg='white',
            height=2,
            bd=0,
            cursor='hand2'
        )
        self.restart_button.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(5, 0))
    
    def create_results_section(self, parent):
        results_container = tk.Frame(parent, bg=get_color('bg'))
        results_container.pack(fill=tk.BOTH, expand=True)
        
        self.results_canvas = tk.Canvas(results_container, bg=get_color('bg'), highlightthickness=0)
        results_scrollbar = ttk.Scrollbar(results_container, orient="vertical", command=self.results_canvas.yview)
        
        self.results_frame = tk.Frame(self.results_canvas, bg=get_color('bg'))
        
        self.results_canvas.configure(yscrollcommand=results_scrollbar.set)
        
        results_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.results_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.results_window_id = self.results_canvas.create_window(
            (0, 0), window=self.results_frame, anchor="nw", width=400
        )
        
        self.results_frame.bind("<Configure>", 
                               lambda e: self.results_canvas.configure(
                                   scrollregion=self.results_canvas.bbox("all")))
        self.results_canvas.bind("<Configure>", 
                                lambda e: self.results_canvas.itemconfig(
                                    self.results_window_id, width=e.width))
    
    def get_frame(self):
        return self.frame
    
    def show_number(self, number, info_text):
        self.number_label.config(text=number)
        self.number_info_label.config(text=info_text)
    
    def show_pause(self, pause_time):
        self.number_label.config(text="...")
        self.number_info_label.config(
            text=f"Пауза... Следующее число через {pause_time} секунд"
        )
    
    def finish_display(self):
        self.number_label.config(text="???")
        self.number_info_label.config(
            text="Вся последовательность показана!\nВведите все числа в поле справа"
        )
        self.input_entry.config(state='normal')
        self.check_button.config(state='normal')
        self.input_entry.focus()
    
    def reset_input(self):
        self.input_entry.config(state='normal')
        self.input_entry.delete('1.0', tk.END)
        self.input_entry.config(state='disabled')
        self.check_button.config(state='disabled')
    
    def get_user_input(self):
        return self.input_entry.get('1.0', tk.END).strip()
    
    def update_progress(self, text):
        self.progress_label.config(text=text)
    
    def clear_results(self):
        for widget in self.results_frame.winfo_children():
            widget.destroy()
    
    def show_results(self, results_data):
        self.clear_results()
        
        results_title = tk.Label(
            self.results_frame,
            text="РЕЗУЛЬТАТЫ ПРОВЕРКИ",
            font=('Arial', 16, 'bold'),
            fg=get_color('primary'),
            bg=get_color('bg'),
            pady=10
        )
        results_title.pack(fill=tk.X)
        
        comparison_container = tk.Frame(self.results_frame, bg=get_color('bg'))
        comparison_container.pack(fill=tk.X, pady=10)
        
        correct_frame = tk.LabelFrame(
            comparison_container,
            text="Правильная последовательность",
            font=('Arial', 12, 'bold'),
            fg=get_color('success'),
            bg=get_color('bg')
        )
        correct_frame.pack(fill=tk.X, pady=5)
        
        correct_text = tk.Text(
            correct_frame,
            font=('Arial', 14),
            height=2,
            wrap=tk.WORD,
            bg='#e8f5e9',
            fg=get_color('dark'),
            bd=1,
            relief=tk.SUNKEN
        )
        correct_text.pack(fill=tk.X, padx=5, pady=5)
        correct_text.insert('1.0', results_data['correct_sequence'])
        correct_text.config(state='disabled')
        
        user_frame = tk.LabelFrame(
            comparison_container,
            text="Ваш ответ",
            font=('Arial', 12, 'bold'),
            fg=get_color('secondary'),
            bg=get_color('bg')
        )
        user_frame.pack(fill=tk.X, pady=5)
        
        user_text = tk.Text(
            user_frame,
            font=('Arial', 14),
            height=2,
            wrap=tk.WORD,
            bg='#e3f2fd',
            fg=get_color('dark'),
            bd=1,
            relief=tk.SUNKEN
        )
        user_text.pack(fill=tk.X, padx=5, pady=5)
        user_text.insert('1.0', results_data['user_sequence'])
        user_text.config(state='disabled')
        
        if results_data['comparison']:
            detail_frame = tk.LabelFrame(
                self.results_frame,
                text="Подробное сравнение по позициям",
                font=('Arial', 12, 'bold'),
                fg=get_color('dark'),
                bg=get_color('bg')
            )
            detail_frame.pack(fill=tk.X, pady=10)
            
            for item in results_data['comparison']:
                self.create_comparison_row(detail_frame, item)
        
        result_color = get_color('success') if results_data['is_completely_correct'] else get_color('accent')
        result_text = "✓ ВЕРНО! Последовательность запомнена правильно!" if results_data['is_completely_correct'] else "✗ Есть ошибки в последовательности"
        
        result_frame = tk.Frame(self.results_frame, bg=result_color, relief=tk.RAISED, bd=2)
        result_frame.pack(fill=tk.X, pady=15)
        
        result_label = tk.Label(
            result_frame,
            text=result_text,
            font=('Arial', 14, 'bold'),
            bg=result_color,
            fg='white',
            pady=10
        )
        result_label.pack()
        
        stats_frame = tk.Frame(self.results_frame, bg=get_color('light'), relief=tk.SUNKEN, bd=1)
        stats_frame.pack(fill=tk.X, pady=5)
        
        stats_text = f"Правильно: {results_data['correct_count']}/{results_data['total_count']} ({results_data['percentage']:.1f}%)"
        stats_label = tk.Label(
            stats_frame,
            text=stats_text,
            font=('Arial', 12),
            bg=get_color('light'),
            fg=get_color('dark'),
            pady=5
        )
        stats_label.pack()
        
        self.results_canvas.yview_moveto(0)
    
    def create_comparison_row(self, parent, item):
        row_frame = tk.Frame(parent, bg='white' if item['position'] % 2 == 0 else get_color('light'))
        row_frame.pack(fill=tk.X, padx=5, pady=2)
        
        pos_label = tk.Label(
            row_frame,
            text=f"{item['position']}.",
            font=('Arial', 11, 'bold'),
            width=3,
            anchor='e',
            bg=row_frame['bg'],
            fg=get_color('dark')
        )
        pos_label.pack(side=tk.LEFT, padx=(5, 0))
        
        correct_num = item['correct'] if item['correct'] else "—"
        correct_label = tk.Label(
            row_frame,
            text=correct_num,
            font=('Arial', 12),
            width=8,
            anchor='center',
            bg='#e8f5e9',
            fg=get_color('dark')
        )
        correct_label.pack(side=tk.LEFT, padx=5)
        
        arrow_label = tk.Label(
            row_frame,
            text="→",
            font=('Arial', 12),
            bg=row_frame['bg'],
            fg=get_color('dark')
        )
        arrow_label.pack(side=tk.LEFT, padx=5)
        
        user_num = item['user'] if item['user'] else "—"
        user_bg = '#c8e6c9' if item['match'] else '#ffcdd2'
        user_fg = '#1b5e20' if item['match'] else '#c62828'
        
        user_label = tk.Label(
            row_frame,
            text=user_num,
            font=('Arial', 12),
            width=8,
            anchor='center',
            bg=user_bg,
            fg=user_fg
        )
        user_label.pack(side=tk.LEFT, padx=5)
        
        if item['correct'] and item['user']:
            status_text = "✓" if item['match'] else "✗"
            status_color = get_color('success') if item['match'] else get_color('accent')
            status_label = tk.Label(
                row_frame,
                text=status_text,
                font=('Arial', 14, 'bold'),
                bg=row_frame['bg'],
                fg=status_color
            )
            status_label.pack(side=tk.LEFT, padx=(10, 5))