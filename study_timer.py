"""
study_timer.py - Quản lý timer học tập
"""

from datetime import datetime


class StudyTimer:
    """Class quản lý timer học tập"""
    
    def __init__(self):
        self.study_running = False
        self.study_start_time = None
        self.study_elapsed = 0
        self.study_session_start = None
    
    def start(self):
        """Bắt đầu timer"""
        if self.study_start_time is None:
            self.study_session_start = datetime.now()
        self.study_start_time = datetime.now()
        self.study_running = True
    
    def pause(self):
        """Tạm dừng timer"""
        if self.study_running:
            elapsed = (datetime.now() - self.study_start_time).total_seconds()
            self.study_elapsed += elapsed
            self.study_running = False
    
    def get_elapsed_seconds(self):
        """Lấy tổng số giây đã học"""
        if self.study_running:
            return int(self.study_elapsed + (datetime.now() - self.study_start_time).total_seconds())
        return int(self.study_elapsed)
    
    def get_elapsed_minutes(self):
        """Lấy tổng số phút đã học"""
        return int(self.study_elapsed // 60)
    
    def get_time_display(self):
        """Lấy chuỗi hiển thị thời gian (HH:MM:SS)"""
        total_sec = self.get_elapsed_seconds()
        h = total_sec // 3600
        m = (total_sec % 3600) // 60
        s = total_sec % 60
        return f"{h:02d}:{m:02d}:{s:02d}"
    
    def reset(self):
        """Reset timer về 0"""
        self.study_running = False
        self.study_start_time = None
        self.study_session_start = None
        self.study_elapsed = 0
    
    def is_running(self):
        """Kiểm tra timer có đang chạy không"""
        return self.study_running
    
    def get_session_start(self):
        """Lấy thời điểm bắt đầu session"""
        return self.study_session_start