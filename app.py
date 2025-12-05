
import tkinter as tk
from tkinter import messagebox

from scrollable_frame import ScrollableFrame
from main_menu import MainMenuView
from test_view import TestView
from settings_view import SettingsView
from test_model import TestModel
from statistics import Statistics
from colors import get_color

class MemoryTrainerApp:
    
    def __init__(self, root):
        self.root = root
        self.root.title("Тренажер памяти чисел")
        self.root.geometry("1200x800")
        self.root.minsize(800, 600)
        
        self.settings_vars = {
            'sequence_length': tk.IntVar(value=4),
            'digits_per_number': tk.IntVar(value=2),
            'display_time': tk.IntVar(value=3),
            'pause_time': tk.IntVar(value=1)
        }
        
        self.test_model = TestModel(self.get_current_settings())
        self.statistics = Statistics()
        
        self.main_menu_view = None
        self.test_view = None
        self.settings_view = None
        
        self.current_view = None
        
        self.scrollable_frame = ScrollableFrame(root)
        
        self.show_main_menu()
        
        self.root.bind('<Configure>', self.on_window_resize)
    
    def get_current_settings(self):
        return {
            'sequence_length': self.settings_vars['sequence_length'].get(),
            'digits_per_number': self.settings_vars['digits_per_number'].get(),
            'display_time': self.settings_vars['display_time'].get(),
            'pause_time': self.settings_vars['pause_time'].get()
        }
    
    def show_main_menu(self):
        if not self.main_menu_view:
            content_frame = self.scrollable_frame.get_content_frame()
            self.main_menu_view = MainMenuView(content_frame, self)
        
        if self.current_view:
            self.current_view.get_frame().pack_forget()
        
        self.main_menu_view.get_frame().pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        self.current_view = self.main_menu_view
        
        self.update_stats_display()
        
        self.scrollable_frame.update_scrollregion()
    
    def start_test(self):
        self.test_model.settings = self.get_current_settings()
        
        if not self.test_view:
            content_frame = self.scrollable_frame.get_content_frame()
            self.test_view = TestView(content_frame, self)
        
        if self.current_view:
            self.current_view.get_frame().pack_forget()
        
        self.test_view.get_frame().pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        self.current_view = self.test_view
        
        self.run_test()
        
        self.scrollable_frame.update_scrollregion()
    
    def run_test(self):
        try:
            sequence = self.test_model.start_test()
            
            self.test_view.reset_input()
            
            total_nums = len(sequence)
            total_digits = total_nums * self.test_model.settings['digits_per_number']
            self.test_view.update_progress(
                f"Тест: {total_nums} чисел × {self.test_model.settings['digits_per_number']} цифр = {total_digits} цифр всего"
            )
            
            self.show_next_number()
            
        except Exception as e:
            self.handle_error(f"Ошибка при запуске теста: {str(e)}")
    
    def show_next_number(self):
        if not self.test_model.test_in_progress:
            return
        
        current_number = self.test_model.get_current_number()
        if current_number is None:
            return
        
        total_nums = len(self.test_model.current_sequence)
        current_idx = self.test_model.current_number_index + 1
        
        self.test_view.show_number(
            current_number,
            f"Число {current_idx} из {total_nums}\nЗапомните его!"
        )
        
        self.test_model.next_number()
        
        if self.test_model.current_number_index < len(self.test_model.current_sequence):
            self.root.after(
                self.test_model.settings['display_time'] * 1000,
                self.show_pause
            )
        else:
            self.root.after(
                self.test_model.settings['display_time'] * 1000,
                self.finish_sequence_display
            )
    
    def show_pause(self):
        if not self.test_model.test_in_progress:
            return
        
        self.test_view.show_pause(self.test_model.settings['pause_time'])
        
        self.root.after(
            self.test_model.settings['pause_time'] * 1000,
            self.show_next_number
        )
    
    def finish_sequence_display(self):
        self.test_model.finish_display()
        self.test_view.finish_display()
    
    def check_answer(self):
        try:
            user_input = self.test_view.get_user_input()
            if not user_input:
                messagebox.showwarning("Ошибка", "Введите последовательность чисел!")
                return
            
            result = self.test_model.check_answer(user_input)
            
            self.test_view.show_results(result)
            
            self.statistics.add_result(
                result['is_completely_correct'],
                len(self.test_model.current_sequence)
            )
            
            self.update_stats_display()
            
        except Exception as e:
            self.handle_error(f"Ошибка при проверке ответа: {str(e)}")
    
    def show_settings(self):
        if not self.settings_view:
            self.settings_view = SettingsView(self.root, self, self.settings_vars)
        
        self.settings_view.show()
    
    def restore_default_settings(self):
        self.settings_vars['sequence_length'].set(4)
        self.settings_vars['digits_per_number'].set(2)
        self.settings_vars['display_time'].set(3)
        self.settings_vars['pause_time'].set(1)
    
    def update_stats_display(self):
        if self.main_menu_view:
            stats_text = self.statistics.get_stats_text()
            self.main_menu_view.update_stats(stats_text)
    
    def on_window_resize(self, event):
        if event and event.widget == self.root:
            self.scrollable_frame.update_scrollregion()
    
    def handle_error(self, error_message):
        print(f"Ошибка: {error_message}")
        messagebox.showerror("Ошибка", error_message)
    
    def exit_app(self):
        if messagebox.askyesno("Выход", "Вы уверены, что хотите выйти?"):
            self.root.quit()