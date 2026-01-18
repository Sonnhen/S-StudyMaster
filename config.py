"""
config.py - File cấu hình màu sắc, đường dẫn và các hằng số
"""

import os
import sys

# Xác định base path cho data và music
if getattr(sys, 'frozen', False):
    # Chạy từ exe
    BASE_PATH = os.path.dirname(sys.executable)
else:
    # Chạy từ Python
    BASE_PATH = os.path.dirname(os.path.abspath(__file__))

# Màu sắc giao diện
COLORS = {
    'bg': '#0d1117',
    'card': '#161b22',
    'text': '#c9d1d9',
    'text_light': '#8b949e',
    'primary': '#58a6ff',
    'success': '#238636',
    'warning': '#bb8009',
    'danger': '#da0b0b',
    'music_bg': '#0d1117',
    'timer_bg': '#0d1117',
}

# Đường dẫn files - sử dụng absolute path
CSV_FILE = os.path.join(BASE_PATH, "data", "study_data.csv")
SUBJECTS_FILE = os.path.join(BASE_PATH, "data", "subjects.csv")
MUSIC_FOLDER = os.path.join(BASE_PATH, "music")

# Icon files
ICON_START = "icon/bd.png"
ICON_PAUSE = "icon/td.png"
ICON_END = "icon/kt.png"
ICON_PLAY = "icon/play.png"
ICON_PAUSE_MUSIC = "icon/pa.png"
ICON_APP = "icon/icon.png"  # Logo PNG cho app
ICON_ICO = "icon/icon.ico"  # Icon ICO cho Windows

# Danh sách môn học mặc định
DEFAULT_SUBJECTS = ['Toan', 'Ly', 'Hoa', 'Anh', 'Van']

# Cấu hình pygame
PYGAME_CONFIG = {
    'frequency': 44100,
    'size': -16,
    'channels': 2,
    'buffer': 512
}

# Cấu hình window
WINDOW_TITLE = "📚 S - Study Master"
WINDOW_SIZE = "720x375"
WINDOW_BG = COLORS['bg']