"""
ui_components.py - Các component giao diện tái sử dụng
"""

import tkinter as tk
from tkinter import ttk
from config import COLORS


def setup_notebook_style():
    """Thiết lập style cho notebook"""
    style = ttk.Style()
    style.theme_use('clam')
    
    style.configure('TNotebook', 
                   background=COLORS['bg'], 
                   borderwidth=0,
                   tabmargins=[2, 2, 2, 0])
    
    style.configure('TNotebook.Tab', 
                   background='#21262d',
                   foreground=COLORS['text_light'],
                   padding=[16, 6],
                   font=('Segoe UI', 10, 'bold'),
                   borderwidth=0)
    
    style.map('TNotebook.Tab', 
              background=[('selected', COLORS['primary']), 
                         ('active', '#2d333b')],
              foreground=[('selected', 'white'),
                         ('active', COLORS['text'])],
              expand=[('selected', [1, 1, 1, 0])])


def create_card_frame(parent, bg=None):
    """Tạo frame dạng card"""
    if bg is None:
        bg = COLORS['card']
    return tk.Frame(parent, bg=bg)


def create_label(parent, text, **kwargs):
    """Tạo label với style mặc định"""
    defaults = {
        'bg': COLORS['bg'],
        'fg': COLORS['text'],
        'font': ('Segoe UI', 10)
    }
    defaults.update(kwargs)
    return tk.Label(parent, text=text, **defaults)


def create_button(parent, text, command, style='primary', **kwargs):
    """Tạo button với style định sẵn"""
    styles = {
        'primary': {'bg': COLORS['primary'], 'fg': 'white'},
        'success': {'bg': COLORS['success'], 'fg': 'white'},
        'danger': {'bg': COLORS['danger'], 'fg': 'white'},
        'secondary': {'bg': '#2d333b', 'fg': COLORS['text']},
    }
    
    defaults = {
        'relief': 'flat',
        'font': ('Segoe UI', 10),
        'cursor': 'hand2',
        'padx': 12,
        'pady': 6
    }
    defaults.update(styles.get(style, {}))
    defaults.update(kwargs)
    
    return tk.Button(parent, text=text, command=command, **defaults)


def create_icon_button(parent, image_path, command, **kwargs):
    """Tạo button với icon"""
    defaults = {
        'bg': COLORS['bg'],
        'relief': 'flat',
        'borderwidth': 0,
        'activebackground': COLORS['bg'],
        'cursor': 'hand2'
    }
    defaults.update(kwargs)
    
    try:
        img = tk.PhotoImage(file=image_path)
        btn = tk.Button(parent, image=img, command=command, **defaults)
        btn.image = img  # Keep reference
        return btn
    except:
        # Fallback nếu không load được icon
        return create_button(parent, "▶", command, **kwargs)


def format_time(minutes):
    """Format phút thành chuỗi giờ:phút"""
    h, m = divmod(minutes, 60)
    if h > 0:
        return f"{h}h {m}p"
    return f"{m}p"