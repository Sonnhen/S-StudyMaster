"""
music_manager.py - Quản lý phát nhạc nền
"""

import pygame
import os
from config import MUSIC_FOLDER, PYGAME_CONFIG


class MusicManager:
    """Class quản lý nhạc nền"""
    
    def __init__(self):
        pygame.mixer.init(
            frequency=PYGAME_CONFIG['frequency'],
            size=PYGAME_CONFIG['size'],
            channels=PYGAME_CONFIG['channels'],
            buffer=PYGAME_CONFIG['buffer']
        )
        
        self.music_playing = False
        self.music_paused = False
        self.music_files = []
        self.current_track_index = 0
        
        self.load_music_files()
    
    def load_music_files(self):
        """Load danh sách file nhạc từ thư mục music"""
        if not os.path.exists(MUSIC_FOLDER):
            os.makedirs(MUSIC_FOLDER)
        
        exts = ['.mp3', '.wav', '.ogg']
        self.music_files = [
            os.path.join(MUSIC_FOLDER, f) 
            for f in os.listdir(MUSIC_FOLDER) 
            if any(f.lower().endswith(e) for e in exts)
        ]
        self.music_files.sort()
    
    def toggle_music(self):
        """Bật/tắt nhạc"""
        if not self.music_files:
            return False
        
        if not self.music_playing:
            if not self.music_paused:
                pygame.mixer.music.load(self.music_files[self.current_track_index])
                pygame.mixer.music.play(-1)
            else:
                pygame.mixer.music.unpause()
            
            self.music_playing = True
            self.music_paused = False
            return True
        else:
            pygame.mixer.music.pause()
            self.music_paused = True
            self.music_playing = False
            return False
    
    def get_current_track_name(self):
        """Lấy tên bài hát hiện tại"""
        if not self.music_files:
            return "Chưa có nhạc"
        
        from pathlib import Path
        return Path(self.music_files[self.current_track_index]).stem
    
    def has_music(self):
        """Kiểm tra có file nhạc không"""
        return len(self.music_files) > 0