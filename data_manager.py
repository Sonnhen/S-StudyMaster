"""
data_manager.py - Quản lý đọc/ghi dữ liệu CSV
"""

import csv
import os
from datetime import datetime
from config import CSV_FILE, SUBJECTS_FILE, DEFAULT_SUBJECTS


class DataManager:
    """Class quản lý dữ liệu CSV"""
    
    @staticmethod
    def setup_csv():
        """Tạo file CSV chính nếu chưa có"""
        if not os.path.exists(CSV_FILE):
            with open(CSV_FILE, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow(['Mon hoc', 'Ngay hoc', 'So phut hoc', 'Thoi gian hoc'])
    
    @staticmethod
    def load_subjects():
        """Load danh sách môn học từ file"""
        if not os.path.exists(SUBJECTS_FILE):
            DataManager.save_subjects(DEFAULT_SUBJECTS)
            return DEFAULT_SUBJECTS.copy()
        
        try:
            with open(SUBJECTS_FILE, 'r', encoding='utf-8-sig') as f:
                reader = csv.reader(f)
                subjects = [row[0] for row in reader if row]
                return subjects if subjects else DEFAULT_SUBJECTS.copy()
        except UnicodeDecodeError:
            with open(SUBJECTS_FILE, 'r', encoding='latin-1') as f:
                reader = csv.reader(f)
                subjects = [row[0] for row in reader if row]
                return subjects if subjects else DEFAULT_SUBJECTS.copy()
    
    @staticmethod
    def save_subjects(subjects):
        """Lưu danh sách môn học"""
        with open(SUBJECTS_FILE, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            for subj in subjects:
                writer.writerow([subj])
    
    @staticmethod
    def save_study_session(subject, date, minutes, time_range):
        """Lưu một phiên học"""
        with open(CSV_FILE, 'a', newline='', encoding='utf-8-sig') as f:
            csv.writer(f).writerow([subject, date, minutes, time_range])
    
    @staticmethod
    def get_total_time():
        """Tính tổng thời gian học từ tất cả dữ liệu"""
        if not os.path.exists(CSV_FILE):
            return 0
        
        total = 0
        try:
            with open(CSV_FILE, 'r', encoding='utf-8-sig') as f:
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    if len(row) >= 3:
                        try:
                            total += int(row[2])
                        except:
                            pass
        except UnicodeDecodeError:
            with open(CSV_FILE, 'r', encoding='latin-1') as f:
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    if len(row) >= 3:
                        try:
                            total += int(row[2])
                        except:
                            pass
        return total
    
    @staticmethod
    def get_subject_times():
        """Tính thời gian học cho mỗi môn"""
        subject_times = {}
        if not os.path.exists(CSV_FILE):
            return subject_times
        
        try:
            with open(CSV_FILE, 'r', encoding='utf-8-sig') as f:
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    if len(row) >= 3:
                        try:
                            subj = row[0]
                            mins = int(row[2])
                            subject_times[subj] = subject_times.get(subj, 0) + mins
                        except:
                            pass
        except UnicodeDecodeError:
            with open(CSV_FILE, 'r', encoding='latin-1') as f:
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    if len(row) >= 3:
                        try:
                            subj = row[0]
                            mins = int(row[2])
                            subject_times[subj] = subject_times.get(subj, 0) + mins
                        except:
                            pass
        return subject_times
    
    @staticmethod
    def get_filtered_data(start_date=None, end_date=None, subject=None):
        """Lấy dữ liệu lọc theo ngày và môn học"""
        dates, mins_list, total = [], [], 0
        
        if not os.path.exists(CSV_FILE):
            return dates, mins_list, total
        
        try:
            with open(CSV_FILE, 'r', encoding='utf-8-sig') as f:
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    if len(row) >= 3:
                        try:
                            # Lọc theo môn
                            if subject and subject != "Tat ca" and row[0] != subject:
                                continue
                            
                            # Lọc theo ngày
                            if start_date and end_date:
                                d = datetime.strptime(row[1], "%d/%m/%Y")
                                if not (start_date <= d <= end_date):
                                    continue
                            
                            dates.append(row[1])
                            m = int(row[2])
                            mins_list.append(m)
                            total += m
                        except:
                            pass
        except UnicodeDecodeError:
            with open(CSV_FILE, 'r', encoding='latin-1') as f:
                reader = csv.reader(f)
                next(reader, None)
                for row in reader:
                    if len(row) >= 3:
                        try:
                            if subject and subject != "Tat ca" and row[0] != subject:
                                continue
                            
                            if start_date and end_date:
                                d = datetime.strptime(row[1], "%d/%m/%Y")
                                if not (start_date <= d <= end_date):
                                    continue
                            
                            dates.append(row[1])
                            m = int(row[2])
                            mins_list.append(m)
                            total += m
                        except:
                            pass
        
        return dates, mins_list, total
    
    @staticmethod
    def rename_subject_in_data(old_name, new_name):
        """Đổi tên môn học trong CSV data"""
        if not os.path.exists(CSV_FILE):
            return
        
        rows = []
        try:
            with open(CSV_FILE, 'r', encoding='utf-8-sig') as f:
                reader = csv.reader(f)
                header = next(reader)
                rows.append(header)
                for row in reader:
                    if row and row[0] == old_name:
                        row[0] = new_name
                    rows.append(row)
        except UnicodeDecodeError:
            with open(CSV_FILE, 'r', encoding='latin-1') as f:
                reader = csv.reader(f)
                header = next(reader)
                rows.append(header)
                for row in reader:
                    if row and row[0] == old_name:
                        row[0] = new_name
                    rows.append(row)
        
        with open(CSV_FILE, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerows(rows)