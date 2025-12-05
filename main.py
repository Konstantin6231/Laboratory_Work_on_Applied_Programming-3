import tkinter as tk
from tkinter import messagebox
from app import MemoryTrainerApp

def main():
    try:
        root = tk.Tk()
        app = MemoryTrainerApp(root)
        
        root.update_idletasks()
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        window_width = 1200
        window_height = 800
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        root.geometry(f'{window_width}x{window_height}+{x}+{y}')
        
        root.protocol("WM_DELETE_WINDOW", app.exit_app)
        
        root.mainloop()
        
    except Exception as e:
        messagebox.showerror("Критическая ошибка", f"Не удалось запустить приложение:\n{str(e)}")

if __name__ == "__main__":
    main()