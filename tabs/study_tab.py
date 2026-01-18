"""
tabs/study_tab.py - Tab học tập với Focus Mode
"""

import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from datetime import datetime
from config import COLORS, ICON_START, ICON_PAUSE, ICON_END, ICON_PLAY, ICON_PAUSE_MUSIC
from ui_components import create_icon_button


class StudyTab:
    """Tab học tập"""
    
    def __init__(self, parent, app):
        self.app = app
        self.frame = tk.Frame(parent, bg=COLORS['bg'])
        self.focus_mode = False
        
        self.frame.grid_columnconfigure(0, weight=7)
        self.frame.grid_columnconfigure(1, weight=3)
        self.frame.grid_rowconfigure(0, weight=1)
        
        self.create_focus_mode_button()
        self.create_timer_section()
        self.create_music_section()
    
    def create_focus_mode_button(self):
        """Tạo nút bật/tắt Focus Mode"""
        self.focus_btn = tk.Button(
            self.frame,
            text="◻",
            command=self.toggle_focus_mode,
            bg=COLORS['card'],
            fg=COLORS['text_light'],
            relief="flat",
            font=('Segoe UI', 12, 'bold'),
            width=2,
            height=1,
            cursor="hand2",
            borderwidth=1,
            highlightthickness=1,
            highlightbackground=COLORS['text_light']
        )
        self.focus_btn.place(relx=1.0, x=-10, y=5, anchor='ne')
    
    def toggle_focus_mode(self):
        """Bật/tắt Focus Mode"""
        self.focus_mode = not self.focus_mode
        
        if self.focus_mode:
            # Ẩn các controls
            self.subject_container.pack_forget()
            self.btn_container.pack_forget()
            self.music_frame.grid_forget()
            
            # Phóng to timer
            self.study_time_label.config(font=('Consolas', 96, 'bold'))
            
            # Đổi icon nút focus
            self.focus_btn.config(text="▣", fg=COLORS['primary'])
            
        else:
            # Hiện lại các controls
            self.subject_container.pack(pady=(10, 5))
            self.study_time_label.pack(pady=10)
            self.btn_container.pack(pady=30)
            self.music_frame.grid(row=0, column=1, sticky="ne", padx=(6, 12), pady=12, ipadx=12, ipady=12)
            
            # Reset font timer
            self.study_time_label.config(font=('Consolas', 72, 'bold'))
            
            # Đổi icon nút focus
            self.focus_btn.config(text="◻", fg=COLORS['text_light'])
    
    def create_timer_section(self):
        """Tạo phần timer chính"""
        timer_frame = tk.Frame(self.frame, bg=COLORS['timer_bg'])
        timer_frame.grid(row=0, column=0, sticky="nsew", padx=(12, 6), pady=12)
        
        # Dropdown chọn môn học
        self.subject_container = tk.Frame(timer_frame, bg=COLORS['timer_bg'])
        self.subject_container.pack(pady=(10, 5))
        
        tk.Label(self.subject_container, text="Mon hoc:", 
                bg=COLORS['timer_bg'], fg=COLORS['text_light'],
                font=('Segoe UI', 11))
        
        self.subject_var = tk.StringVar(value=self.app.current_subject or "")
        self.subject_dropdown = ttk.Combobox(
            self.subject_container, 
            textvariable=self.subject_var,
            values=self.app.subjects,
            state="readonly",
            width=20,
            font=('Segoe UI', 11)
        )
        self.subject_dropdown.pack(side="left", padx=5)
        self.subject_dropdown.bind('<<ComboboxSelected>>', self.on_subject_changed)
        
        # Label hiển thị thời gian
        self.study_time_label = tk.Label(
            timer_frame, 
            text="00:00:00",
            font=('Consolas', 72, 'bold'),
            bg=COLORS['timer_bg'], 
            fg="#ffffff",
            padx=20
        )
        self.study_time_label.pack(pady=10)
        
        # Buttons
        self.btn_container = tk.Frame(timer_frame, bg=COLORS['timer_bg'])
        self.btn_container.pack(pady=30)
        
        # Nút Bắt đầu / Tạm dừng
        try:
            self.start_img = tk.PhotoImage(file=ICON_START)
            self.pause_img = tk.PhotoImage(file=ICON_PAUSE)
            self.start_pause_btn = tk.Button(
                self.btn_container, 
                image=self.start_img,
                command=self.toggle_study,
                bg=COLORS['timer_bg'], 
                relief="flat", 
                borderwidth=0,
                activebackground=COLORS['timer_bg'], 
                cursor="hand2"
            )
            self.start_pause_btn.image = self.start_img
        except:
            self.start_pause_btn = tk.Button(
                self.btn_container, 
                text="▶ Bắt đầu",
                command=self.toggle_study,
                bg=COLORS['success'], 
                fg="white",
                font=('Segoe UI', 14, 'bold'), 
                relief="flat", 
                padx=10, 
                pady=5
            )
        self.start_pause_btn.pack(side="left", padx=10)
        
        # Nút Kết thúc
        try:
            self.end_img = tk.PhotoImage(file=ICON_END)
            self.end_btn = tk.Button(
                self.btn_container, 
                image=self.end_img,
                command=self.end_study,
                bg=COLORS['timer_bg'], 
                relief="flat", 
                borderwidth=0,
                activebackground=COLORS['timer_bg'], 
                cursor="hand2",
                state="disabled"
            )
            self.end_btn.image = self.end_img
        except:
            self.end_btn = tk.Button(
                self.btn_container, 
                text="Kết thúc",
                command=self.end_study,
                bg=COLORS['danger'], 
                fg="white",
                font=('Segoe UI', 14, 'bold'), 
                relief="flat", 
                padx=10, 
                pady=5,
                state="disabled"
            )
        self.end_btn.pack(side="left", padx=10)
    
    def create_music_section(self):
        """Tạo phần nhạc nền"""
        self.music_frame = tk.Frame(self.frame, bg=COLORS['music_bg'])
        self.music_frame.grid(row=0, column=1, sticky="ne", padx=(6, 12), pady=12, ipadx=12, ipady=12)
        
        tk.Label(
            self.music_frame, 
            text="Nhạc nền", 
            font=('Segoe UI', 13, 'bold'),
            bg=COLORS['music_bg'], 
            fg=COLORS['text_light']
        ).pack(pady=(8, 12))
        
        self.track_label = tk.Label(
            self.music_frame, 
            text="Chưa có nhạc",
            font=('Segoe UI', 11),
            bg=COLORS['music_bg'], 
            fg=COLORS['text'],
            wraplength=180, 
            justify="center"
        )
        self.track_label.pack(pady=6)
        
        # Nút Play / Pause nhạc
        try:
            self.play_icon = tk.PhotoImage(file=ICON_PLAY)
            self.pause_icon = tk.PhotoImage(file=ICON_PAUSE_MUSIC)
            
            self.music_btn = tk.Button(
                self.music_frame, 
                image=self.play_icon,
                command=self.toggle_music,
                bg=COLORS['music_bg'], 
                relief="flat", 
                borderwidth=0,
                activebackground=COLORS['music_bg'], 
                cursor="hand2",
                state="disabled" if not self.app.music_manager.has_music() else "normal"
            )
            self.music_btn.image = self.play_icon
            self.music_btn.pack(pady=12)
        except Exception as e:
            print("Không load được play.png / pa.png:", e)
            self.music_btn = tk.Button(
                self.music_frame, 
                text="▶",
                command=self.toggle_music,
                bg=COLORS['primary'], 
                fg="white",
                font=('Segoe UI', 28), 
                width=3, 
                relief="flat"
            )
            self.music_btn.pack(pady=12)
        
        # Hiển thị tên bài hát
        if self.app.music_manager.has_music():
            name = self.app.music_manager.get_current_track_name()
            self.track_label.config(text=name.replace(" - ", "\n"))
    
    def on_subject_changed(self, event=None):
        """Khi người dùng chọn môn học khác"""
        self.app.current_subject = self.subject_var.get()
        self.app.on_subject_changed()
    
    def toggle_music(self):
        """Bật/tắt nhạc"""
        if not self.app.music_manager.has_music():
            messagebox.showinfo("Thông báo", "Thêm file .mp3/.wav/.ogg vào thư mục 'music'")
            return
        
        is_playing = self.app.music_manager.toggle_music()
        
        try:
            if is_playing:
                self.music_btn.config(image=self.pause_icon)
                self.music_btn.image = self.pause_icon
            else:
                self.music_btn.config(image=self.play_icon)
                self.music_btn.image = self.play_icon
        except:
            pass
    
    def toggle_study(self):
        """Bắt đầu/Tạm dừng học"""
        if not self.app.current_subject:
            messagebox.showwarning("Canh bao", "Vui long chon mon hoc!")
            return
        
        if not self.app.timer.is_running():
            self.app.timer.start()
            try:
                self.start_pause_btn.config(image=self.pause_img)
                self.start_pause_btn.image = self.pause_img
            except:
                pass
            self.end_btn.config(state="normal")
            self.subject_dropdown.config(state="disabled")
        else:
            self.app.timer.pause()
            try:
                self.start_pause_btn.config(image=self.start_img)
                self.start_pause_btn.image = self.start_img
            except:
                pass
    
    def end_study(self):
        """Kết thúc phiên học"""
        session_start = self.app.timer.get_session_start()
        if session_start is None:
            return
        
        if self.app.timer.is_running():
            self.app.timer.pause()
        
        minutes = self.app.timer.get_elapsed_minutes()
        if minutes == 0:
            messagebox.showwarning("Canh bao", "Thoi gian hoc qua ngan!")
            return
        
        date = session_start.strftime("%d/%m/%Y")
        start_t = session_start.strftime("%H:%M")
        end_t = datetime.now().strftime("%H:%M")
        
        # Lưu dữ liệu
        from data_manager import DataManager
        DataManager.save_study_session(
            self.app.current_subject, 
            date, 
            minutes, 
            f"{start_t} - {end_t}"
        )
        
        from ui_components import format_time
        time_str = format_time(minutes)
        messagebox.showinfo("Hoan tat", f"Da luu {time_str} hoc mon {self.app.current_subject}!")
        
        # Reset
        self.app.timer.reset()
        self.study_time_label.config(text="00:00:00")
        try:
            self.start_pause_btn.config(image=self.start_img)
            self.start_pause_btn.image = self.start_img
        except:
            pass
        self.end_btn.config(state="disabled")
        self.subject_dropdown.config(state="readonly")
        
        # Cập nhật stats
        self.app.update_all_stats()
    
    def update_time_display(self):
        """Cập nhật hiển thị thời gian"""
        self.study_time_label.config(text=self.app.timer.get_time_display())
    
    def refresh_subjects_dropdown(self):
        """Cập nhật dropdown môn học"""
        self.subject_dropdown['values'] = self.app.subjects
        if self.app.current_subject:
            self.subject_var.set(self.app.current_subject)