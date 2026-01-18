"""
main.py - File chính khởi động ứng dụng Study Master
"""

import tkinter as tk
from tkinter import ttk
import os
import sys
from config import WINDOW_TITLE, WINDOW_SIZE, WINDOW_BG, COLORS, ICON_APP, ICON_ICO
from data_manager import DataManager
from music_manager import MusicManager
from study_timer import StudyTimer
from ui_components import setup_notebook_style, format_time

# Import các tab
from tabs.study_tab import StudyTab
from tabs.stats_tab import StatsTab
from tabs.subjects_tab import SubjectsTab


class StudyApp:
    """Class chính quản lý ứng dụng"""
    
    def __init__(self, root):
        self.root = root
        self.root.title(WINDOW_TITLE)
        self.root.geometry(WINDOW_SIZE)
        self.root.configure(bg=WINDOW_BG)
        self.root.resizable(False, False)
        
        # Fix đường dẫn khi chạy từ EXE
        self.setup_paths()
        
        # Set icon cho app
        self.set_app_icon()
        
        # Khởi tạo managers
        DataManager.setup_csv()
        self.subjects = DataManager.load_subjects()
        self.current_subject = self.subjects[0] if self.subjects else None
        
        self.music_manager = MusicManager()
        self.timer = StudyTimer()
        
        # Setup UI
        setup_notebook_style()
        
        # Tạo notebook
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=8, pady=(0, 6))
        
        # Label tổng tích lũy
        self.total_all_label = tk.Label(
            root,
            text="📊 Tổng tích lũy: 0h 0p",
            bg=COLORS['bg'],
            fg=COLORS['primary'],
            font=('Segoe UI', 10, 'bold')
        )
        
        # Tạo các tab
        self.study_tab = StudyTab(self.notebook, self)
        self.stats_tab = StatsTab(self.notebook, self)
        self.subjects_tab = SubjectsTab(self.notebook, self)
        
        self.notebook.add(self.study_tab.frame, text="  Học Tập  ")
        self.notebook.add(self.stats_tab.frame, text="  Thống Kê  ")
        self.notebook.add(self.subjects_tab.frame, text="  Môn Học  ")
        
        # Position và update
        self.root.after(0, self.position_total_all_label)
        self.update_total_all_time()
        self.start_update_loops()
    
    def set_app_icon(self):
        """Thiết lập icon cho ứng dụng"""
        try:
            # Thử load icon.ico cho Windows
            if os.path.exists(ICON_ICO):
                self.root.iconbitmap(ICON_ICO)
            # Fallback sang icon.png
            elif os.path.exists(ICON_APP):
                icon_img = tk.PhotoImage(file=ICON_APP)
                self.root.iconphoto(True, icon_img)
        except Exception as e:
            print(f"Không thể load icon: {e}")
    
    def setup_paths(self):
        """Thiết lập đường dẫn và tạo thư mục cần thiết"""
        # Xử lý đường dẫn khi chạy từ EXE
        if getattr(sys, 'frozen', False):
            # Chạy từ exe - PyInstaller tạo thư mục tạm
            application_path = sys._MEIPASS
            # Nhưng data phải lưu ở thư mục exe
            base_path = os.path.dirname(sys.executable)
        else:
            # Chạy từ Python
            application_path = os.path.dirname(os.path.abspath(__file__))
            base_path = application_path
        
        # Chuyển working directory về thư mục chứa resources (icon, tabs)
        os.chdir(application_path)
        
        # Tạo thư mục data và music ở nơi exe được chạy
        data_dir = os.path.join(base_path, 'data')
        music_dir = os.path.join(base_path, 'music')
        
        if not os.path.exists(data_dir):
            os.makedirs(data_dir)
        
        if not os.path.exists(music_dir):
            os.makedirs(music_dir)
    
    def position_total_all_label(self):
        """Canh 'Tổng tích lũy' ngang hàng với tab Notebook"""
        self.root.update_idletasks()
        y_pos = 6
        try:
            bbox = self.notebook.bbox(0)
            if bbox:
                _x, y, _w, h = bbox
                lh = self.total_all_label.winfo_reqheight()
                y_pos = y + max(0, (h - lh) // 2)
        except Exception:
            pass
        self.total_all_label.place(in_=self.notebook, relx=1.0, x=-12, y=y_pos, anchor='ne')
    
    def update_total_all_time(self):
        """Cập nhật tổng thời gian học từ tất cả dữ liệu"""
        total = DataManager.get_total_time()
        time_str = format_time(total)
        self.total_all_label.config(text=f"📊 Tong tich luy: {time_str}")
    
    def start_update_loops(self):
        """Bắt đầu các vòng lặp cập nhật"""
        self.update_study_time()
        self.update_music_time()
    
    def update_study_time(self):
        """Cập nhật hiển thị thời gian học"""
        self.study_tab.update_time_display()
        self.root.after(200, self.update_study_time)
    
    def update_music_time(self):
        """Cập nhật trạng thái nhạc (placeholder cho tương lai)"""
        self.root.after(800, self.update_music_time)
    
    def on_subject_changed(self):
        """Callback khi môn học được chọn thay đổi"""
        # Cập nhật stats tab
        if hasattr(self.stats_tab, 'stats_subject_var'):
            self.stats_tab.stats_subject_var.set(self.current_subject)
            self.stats_tab.load_stats()
    
    def update_all_dropdowns(self):
        """Cập nhật tất cả dropdown môn học"""
        self.study_tab.refresh_subjects_dropdown()
        self.stats_tab.refresh_subjects_dropdown()
    
    def update_all_stats(self):
        """Cập nhật tất cả thống kê"""
        self.stats_tab.load_stats()
        self.subjects_tab.refresh_subjects_list()
        self.update_total_all_time()


def main():
    """Hàm main khởi chạy ứng dụng"""
    root = tk.Tk()
    app = StudyApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()