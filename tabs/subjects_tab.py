"""
tabs/subjects_tab.py - Tab quản lý môn học
"""

import tkinter as tk
from tkinter import messagebox, simpledialog
from config import COLORS
from data_manager import DataManager
from ui_components import format_time


class SubjectsTab:
    """Tab quản lý môn học"""
    
    def __init__(self, parent, app):
        self.app = app
        self.frame = tk.Frame(parent, bg=COLORS['bg'])
        
        self.create_header()
        self.create_listbox()
        self.create_actions()
        self.refresh_subjects_list()
    
    def create_header(self):
        """Tạo header"""
        header = tk.Frame(self.frame, bg=COLORS['card'])
        header.pack(fill="x", padx=15, pady=12)
        
        tk.Label(
            header, 
            text="Subject/Skill management", 
            font=('Segoe UI', 14, 'bold'),
            bg=COLORS['card'], 
            fg=COLORS['text']
        ).pack(side="left", padx=10)
        
        tk.Button(
            header, 
            text="+ Add new subject", 
            command=self.add_subject,
            bg=COLORS['success'], 
            fg="white", 
            relief="flat",
            font=('Segoe UI', 10, 'bold'), 
            padx=15, 
            pady=6,
            cursor="hand2"
        ).pack(side="right", padx=10)
    
    def create_listbox(self):
        """Tạo listbox môn học"""
        list_frame = tk.Frame(self.frame, bg=COLORS['bg'], height=200)
        list_frame.pack(fill="x", padx=15, pady=(0, 12))
        list_frame.pack_propagate(False)

        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")
        
        self.subjects_listbox = tk.Listbox(
            list_frame, 
            bg=COLORS['card'], 
            fg=COLORS['text'],
            font=('Segoe UI', 12),
            selectbackground=COLORS['primary'],
            selectforeground='white',
            relief="flat",
            borderwidth=0,
            highlightthickness=0,
            yscrollcommand=scrollbar.set
        )
        self.subjects_listbox.pack(fill="both", expand=True, padx=2, pady=2)
        scrollbar.config(command=self.subjects_listbox.yview)
    
    def create_actions(self):
        """Tạo nút hành động"""
        action_frame = tk.Frame(self.frame, bg=COLORS['bg'])
        action_frame.pack(fill="x", padx=15, pady=(0, 12))
        
        tk.Button(
            action_frame, 
            text="Rename", 
            command=self.rename_subject,
            bg='#2d333b', 
            fg=COLORS['text'], 
            relief="flat",
            font=('Segoe UI', 10), 
            padx=15, 
            pady=6,
            cursor="hand2"
        ).pack(side="left", padx=5)
        
        tk.Button(
            action_frame, 
            text="Delete", 
            command=self.delete_subject,
            bg=COLORS['danger'], 
            fg="white", 
            relief="flat",
            font=('Segoe UI', 10), 
            padx=15, 
            pady=6,
            cursor="hand2"
        ).pack(side="left", padx=5)
        
        tk.Label(
            action_frame, 
            text="Thong ke theo mon →", 
            bg=COLORS['bg'], 
            fg=COLORS['text_light'],
            font=('Segoe UI', 10)
        ).pack(side="left", padx=15)
    
    def refresh_subjects_list(self):
        """Cập nhật danh sách môn học trong listbox"""
        self.subjects_listbox.delete(0, tk.END)
        
        # Tính thời gian học cho mỗi môn
        subject_times = DataManager.get_subject_times()
        
        for subj in self.app.subjects:
            total_mins = subject_times.get(subj, 0)
            if total_mins > 0:
                time_str = format_time(total_mins)
                display = f"{subj}  ({time_str})"
            else:
                display = f"{subj}  (chua hoc)"
            self.subjects_listbox.insert(tk.END, display)
    
    def add_subject(self):
        """Thêm môn học mới"""
        name = simpledialog.askstring("Them mon hoc", "Nhap ten mon hoc / ky nang:")
        if name and name.strip():
            name = name.strip()
            if name in self.app.subjects:
                messagebox.showwarning("Canh bao", "Mon hoc nay da ton tai!")
                return
            
            self.app.subjects.append(name)
            DataManager.save_subjects(self.app.subjects)
            
            self.app.update_all_dropdowns()
            self.refresh_subjects_list()
            messagebox.showinfo("Successful", f"Added '{name}'")
    
    def rename_subject(self):
        """Đổi tên môn học"""
        selection = self.subjects_listbox.curselection()
        if not selection:
            messagebox.showwarning("Canh bao", "Vui long chon mon can doi ten!")
            return
        
        idx = selection[0]
        old_name = self.app.subjects[idx]
        
        new_name = simpledialog.askstring(
            "Doi ten mon hoc", 
            f"Doi ten '{old_name}' thanh:",
            initialvalue=old_name
        )
        
        if new_name and new_name.strip() and new_name.strip() != old_name:
            new_name = new_name.strip()
            
            # Cập nhật trong danh sách
            self.app.subjects[idx] = new_name
            DataManager.save_subjects(self.app.subjects)
            
            # Cập nhật trong CSV data
            DataManager.rename_subject_in_data(old_name, new_name)
            
            # Cập nhật current subject nếu đang chọn
            if self.app.current_subject == old_name:
                self.app.current_subject = new_name
            
            self.app.update_all_dropdowns()
            self.refresh_subjects_list()
            messagebox.showinfo("Thanh cong", f"Da doi ten thanh '{new_name}'")
    
    def delete_subject(self):
        """Xóa môn học"""
        selection = self.subjects_listbox.curselection()
        if not selection:
            messagebox.showwarning("Canh bao", "Vui long chon mon can xoa!")
            return
        
        idx = selection[0]
        subj_name = self.app.subjects[idx]
        
        confirm = messagebox.askyesno(
            "Xac nhan", 
            f"Xoa mon '{subj_name}'?\n\nLuu y: Du lieu hoc tap cua mon nay van duoc giu lai."
        )
        
        if confirm:
            self.app.subjects.pop(idx)
            DataManager.save_subjects(self.app.subjects)
            
            # Nếu đang chọn môn này thì chuyển sang môn khác
            if self.app.current_subject == subj_name:
                self.app.current_subject = self.app.subjects[0] if self.app.subjects else None
            
            self.app.update_all_dropdowns()
            self.refresh_subjects_list()
            messagebox.showinfo("Thanh cong", f"Da xoa mon '{subj_name}'")