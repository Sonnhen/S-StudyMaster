# 📚 Study Master - Ứng dụng quản lý học tập

## Cấu trúc project

```
study_master/
│
├── main.py                 # File chính chạy ứng dụng
├── config.py              # Cấu hình màu sắc, đường dẫn
├── data_manager.py        # Quản lý dữ liệu CSV
├── music_manager.py       # Quản lý nhạc nền
├── study_timer.py         # Quản lý timer học tập
├── ui_components.py       # Components giao diện tái sử dụng
│
├── tabs/                  # Thư mục chứa các tab
│   ├── __init__.py
│   ├── study_tab.py       # Tab học tập
│   ├── stats_tab.py       # Tab thống kê
│   └── subjects_tab.py    # Tab quản lý môn học
│
├── music/                 # Thư mục chứa file nhạc (mp3, wav, ogg)
├── study_data.csv         # Dữ liệu học tập
├── subjects.csv           # Danh sách môn học
│
└── README.md              # File này
```

## Cài đặt

### Yêu cầu
- Python 3.7+
- tkinter (có sẵn với Python)
- pygame
- matplotlib

### Cài đặt thư viện

```bash
pip install pygame matplotlib
```

## Chạy ứng dụng

```bash
python main.py
```

## Tính năng

### 1. Tab Học Tập
- Chọn môn học từ dropdown
- Bắt đầu/tạm dừng/kết thúc phiên học
- Phát nhạc nền từ thư mục `music/`
- Hiển thị thời gian học realtime

### 2. Tab Thống Kê
- Xem biểu đồ thời gian học theo ngày
- Lọc theo môn học cụ thể hoặc tất cả
- Lọc theo tuần/tháng hoặc khoảng thời gian tùy chọn
- Hiển thị tổng thời gian học

### 3. Tab Môn Học
- Thêm môn học/kỹ năng mới
- Đổi tên môn học
- Xóa môn học
- Xem thời gian đã học cho mỗi môn

## Chi tiết các file

### config.py
Chứa tất cả cấu hình:
- Màu sắc giao diện (dark theme)
- Đường dẫn file CSV, thư mục nhạc
- Danh sách môn học mặc định
- Cấu hình pygame

### data_manager.py
Quản lý dữ liệu:
- Đọc/ghi CSV
- Tính tổng thời gian học
- Lọc dữ liệu theo môn/ngày
- Đổi tên môn học trong dữ liệu

### music_manager.py
Quản lý nhạc:
- Load file nhạc từ thư mục
- Play/pause nhạc
- Lấy tên bài hát hiện tại

### study_timer.py
Quản lý timer:
- Bắt đầu/tạm dừng/reset timer
- Tính thời gian đã học
- Format hiển thị thời gian

### ui_components.py
Components UI tái sử dụng:
- Setup style cho notebook
- Tạo button, label với style sẵn
- Format thời gian (phút → giờ:phút)

### tabs/study_tab.py
Tab học tập:
- Giao diện timer và điều khiển
- Dropdown chọn môn học
- Phần nhạc nền
- Xử lý logic học tập

### tabs/stats_tab.py
Tab thống kê:
- Filter theo ngày/môn
- Vẽ biểu đồ matplotlib
- Hiển thị tổng thời gian

### tabs/subjects_tab.py
Tab quản lý môn:
- Listbox hiển thị môn học
- CRUD operations cho môn học
- Hiển thị thời gian đã học

### main.py
File chính:
- Khởi tạo app
- Quản lý các tab
- Điều phối giữa các components
- Update loops

## Mở rộng

### Thêm tab mới
1. Tạo file `tabs/new_tab.py`
2. Tạo class `NewTab` với `__init__(self, parent, app)`
3. Import và khởi tạo trong `main.py`

### Thêm màu sắc mới
Thêm vào dict `COLORS` trong `config.py`

### Thêm tính năng mới
- Chức năng dữ liệu → `data_manager.py`
- Chức năng UI → `ui_components.py`
- Logic riêng → Tạo file manager mới

## Lưu ý

- File nhạc phải ở trong thư mục `music/`
- Format ngày: `dd/mm/yyyy`
- Dữ liệu được lưu tự động sau mỗi phiên học
- Icon files (bd.png, td.png, kt.png, play.png, pa.png) phải cùng thư mục với main.py

## Troubleshooting

### Không hiển thị icon
Đảm bảo các file PNG nằm cùng thư mục với `main.py`

### Lỗi encoding CSV
App tự động xử lý cả UTF-8 và Latin-1

### Nhạc không phát
- Kiểm tra thư mục `music/` có file nhạc
- Định dạng hỗ trợ: mp3, wav, ogg
- Kiểm tra pygame đã cài đặt đúng