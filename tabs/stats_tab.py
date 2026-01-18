"""
tabs/stats_tab.py - Tab thống kê
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from config import COLORS
from data_manager import DataManager
from ui_components import format_time


class StatsTab:
    """Tab thống kê"""
    
    def __init__(self, parent, app):
        self.app = app
        self.frame = tk.Frame(parent, bg=COLORS['bg'])
        
        self.create_filter_section()
        self.create_chart_section()
        self.load_stats()
    
    def create_filter_section(self):
        """Tạo phần filter"""
        filter_frame = tk.Frame(self.frame, bg=COLORS['card'])
        filter_frame.pack(fill="x", padx=15, pady=12)
        
        # Cột bên trái - Lọc ngày
        left_filter = tk.Frame(filter_frame, bg=COLORS['card'])
        left_filter.pack(side="left", fill="x", expand=True)
        
        # Dropdown chọn môn
        tk.Label(
            left_filter, 
            text="Mon:", 
            bg=COLORS['card'], 
            fg=COLORS['text_light'], 
            font=('Segoe UI', 9)
        )
        
        self.stats_subject_var = tk.StringVar(value=self.app.current_subject or "Tat ca")
        subject_values = ["All"] + self.app.subjects
        self.stats_subject_combo = ttk.Combobox(
            left_filter, 
            textvariable=self.stats_subject_var,
            values=subject_values,
            state="readonly",
            width=12,
            font=('Segoe UI', 9)
        )
        self.stats_subject_combo.grid(row=0, column=1, padx=3)
        self.stats_subject_combo.bind('<<ComboboxSelected>>', lambda e: self.load_stats())
        
        # Nút nhanh
        tk.Button(
            left_filter, 
            text="Week", 
            command=self.filter_this_week,
            bg='#2d333b', 
            fg=COLORS['text'], 
            relief="flat",
            font=('Segoe UI', 9), 
            padx=8, 
            pady=4,
            cursor="hand2"
        ).grid(row=0, column=2, padx=3)
        
        tk.Button(
            left_filter, 
            text="Month", 
            command=self.filter_this_month,
            bg='#2d333b', 
            fg=COLORS['text'], 
            relief="flat",
            font=('Segoe UI', 9), 
            padx=8, 
            pady=4,
            cursor="hand2"
        ).grid(row=0, column=3, padx=3)
        
        # Date inputs
        tk.Label(
            left_filter, 
            text="Từ:", 
            bg=COLORS['card'], 
            fg=COLORS['text_light'], 
            font=('Segoe UI', 9)
        ).grid(row=0, column=4, padx=3)
        
        self.from_date = tk.Entry(
            left_filter, 
            width=10, 
            bg="#0d1117", 
            fg="white", 
            insertbackground="white", 
            font=('Segoe UI', 9)
        )
        self.from_date.insert(0, (datetime.now() - timedelta(days=7)).strftime("%d/%m/%Y"))
        self.from_date.grid(row=0, column=5, padx=2)
        
        tk.Label(
            left_filter, 
            text="Đến:", 
            bg=COLORS['card'], 
            fg=COLORS['text_light'], 
            font=('Segoe UI', 9)
        ).grid(row=0, column=6, padx=3)
        
        self.to_date = tk.Entry(
            left_filter, 
            width=10, 
            bg="#0d1117", 
            fg="white", 
            insertbackground="white", 
            font=('Segoe UI', 9)
        )
        self.to_date.insert(0, datetime.now().strftime("%d/%m/%Y"))
        self.to_date.grid(row=0, column=7, padx=2)
        
        tk.Button(
            left_filter, 
            text="Sort", 
            command=self.filter_stats,
            bg=COLORS['primary'], 
            fg="white", 
            relief="flat",
            font=('Segoe UI', 9, 'bold'), 
            padx=12, 
            pady=4,
            cursor="hand2"
        ).grid(row=0, column=8, padx=8)
        
        # Cột bên phải - Tổng giờ học
        self.total_label = tk.Label(
            filter_frame, 
            text="Tong: 0 phut",
            bg=COLORS['card'], 
            fg=COLORS['primary'],
            font=('Segoe UI', 11, 'bold')
        )
        self.total_label.pack(side="right", padx=15)
    
    def create_chart_section(self):
        """Tạo phần biểu đồ"""
        chart_frame = tk.Frame(self.frame, bg='white')
        chart_frame.pack(fill="both", expand=True, padx=15, pady=(0, 12))
        
        self.fig = Figure(figsize=(6.8, 4.0), dpi=100, facecolor='white')
        self.ax = self.fig.add_subplot(111, facecolor='white')
        self.canvas = FigureCanvasTkAgg(self.fig, chart_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=5, pady=5)
    
    def plot_chart(self, dates, minutes):
        """Vẽ biểu đồ"""
        self.ax.clear()
        
        if not dates:
            self.ax.text(0.5, 0.5, 'Chưa có dữ liệu', ha='center', va='center',
                         fontsize=14, color='#666666')
        else:
            hours = [m/60 for m in minutes]
            
            display_dates = []
            for d in dates:
                try:
                    dt = datetime.strptime(d, "%d/%m/%Y")
                    display_dates.append(dt.strftime("%d/%m"))
                except:
                    display_dates.append(d)
            
            bars = self.ax.bar(
                range(len(display_dates)), 
                hours, 
                color=COLORS['primary'], 
                alpha=0.85, 
                width=0.6
            )
            
            self.ax.set_xticks(range(len(display_dates)))
            self.ax.set_xticklabels(display_dates, rotation=45, ha='right', 
                                   color='#333333', fontsize=9)
            self.ax.tick_params(colors='#333333', labelsize=9)
            
            self.ax.spines['top'].set_visible(False)
            self.ax.spines['right'].set_visible(False)
            self.ax.spines['bottom'].set_color('#cccccc')
            self.ax.spines['left'].set_color('#cccccc')
            
            for i, h in enumerate(hours):
                self.ax.text(i, h+0.05, f'{h:.1f}h', ha='center', va='bottom', 
                           color='#333333', fontsize=9, fontweight='bold')
            
            self.ax.yaxis.grid(True, linestyle='--', alpha=0.3, color='#cccccc')
            self.ax.set_axisbelow(True)
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def load_stats(self):
        """Load và hiển thị thống kê (7 ngày gần nhất hoặc theo môn)"""
        selected_subject = self.stats_subject_var.get()
        
        # Đọc dữ liệu
        dates, mins_list, total = DataManager.get_filtered_data(subject=selected_subject)
        
        # Hiển thị 7 ngày gần nhất
        display_dates = dates[-7:] if len(dates) > 7 else dates
        display_mins = mins_list[-7:] if len(mins_list) > 7 else mins_list
        
        self.plot_chart(display_dates, display_mins)
        
        subject_text = f" ({selected_subject})" if selected_subject != "Tat ca" else ""
        time_str = format_time(total)
        self.total_label.config(text=f"{time_str} ({total} phut)")
    
    def filter_stats(self):
        """Lọc thống kê theo khoảng thời gian"""
        try:
            start = datetime.strptime(self.from_date.get(), "%d/%m/%Y")
            end = datetime.strptime(self.to_date.get(), "%d/%m/%Y")
            
            if start > end:
                messagebox.showerror("Loi", "Ngay bat dau phai nho hon ngay ket thuc")
                return
        except:
            messagebox.showerror("Loi", "Ngay phai theo dinh dang dd/mm/yyyy")
            return
        
        selected_subject = self.stats_subject_var.get()
        
        dates, mins_list, total = DataManager.get_filtered_data(start, end, selected_subject)
        
        if not dates:
            messagebox.showinfo("Thong bao", "Khong co du lieu trong khoang thoi gian nay")
        
        self.plot_chart(dates, mins_list)
        
        subject_text = f" ({selected_subject})" if selected_subject != "Tat ca" else ""
        time_str = format_time(total)
        self.total_label.config(
            text=f"{time_str}"
        )
    
    def filter_this_week(self):
        """Lọc dữ liệu tuần này"""
        today = datetime.now()
        start_of_week = today - timedelta(days=today.weekday())
        
        self.from_date.delete(0, tk.END)
        self.from_date.insert(0, start_of_week.strftime("%d/%m/%Y"))
        
        self.to_date.delete(0, tk.END)
        self.to_date.insert(0, today.strftime("%d/%m/%Y"))
        
        self.filter_stats()
    
    def filter_this_month(self):
        """Lọc dữ liệu tháng này"""
        today = datetime.now()
        start_of_month = today.replace(day=1)
        
        self.from_date.delete(0, tk.END)
        self.from_date.insert(0, start_of_month.strftime("%d/%m/%Y"))
        
        self.to_date.delete(0, tk.END)
        self.to_date.insert(0, today.strftime("%d/%m/%Y"))
        
        self.filter_stats()
    
    def refresh_subjects_dropdown(self):
        """Cập nhật dropdown môn học"""
        subject_values = ["Tat ca"] + self.app.subjects
        self.stats_subject_combo['values'] = subject_values