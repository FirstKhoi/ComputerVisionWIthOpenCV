# 🎯 Computer Vision with OpenCV

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Latest-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**Một bộ công cụ Computer Vision mạnh mẽ sử dụng OpenCV, MediaPipe và Face Recognition**

[Tính năng](#-tính-năng) • [Cài đặt](#-cài-đặt) • [Sử dụng](#-sử-dụng) • [Demo](#-demo)

</div>

---

## 📋 Mục lục

- [Giới thiệu](#-giới-thiệu)
- [Tính năng](#-tính-năng)
- [Công nghệ sử dụng](#-công-nghệ-sử-dụng)
- [Cài đặt](#-cài-đặt)
- [Sử dụng](#-sử-dụng)
- [Cấu trúc thư mục](#-cấu-trúc-thư-mục)
- [Demo](#-demo)
- [Đóng góp](#-đóng-góp)

---

## 🌟 Giới thiệu

Project **Computer Vision with OpenCV** là một bộ công cụ mạnh mẽ kết hợp các thuật toán Computer Vision hiện đại để xây dựng các ứng dụng nhận diện khuôn mặt và theo dõi bàn tay theo thời gian thực.

### ✨ Điểm nổi bật

- 🚀 Xử lý real-time với độ chính xác cao
- 🎨 Giao diện trực quan, dễ sử dụng
- 🔧 Module hóa, dễ dàng tùy chỉnh
- 📊 Hiển thị FPS để theo dõi hiệu suất

---

## 🎯 Tính năng

### 👤 Face Recognition Projects

#### 1. **Basic Face Recognition**
- ✅ Nhận diện và so sánh khuôn mặt từ ảnh
- ✅ Tính toán độ tương đồng giữa các khuôn mặt
- ✅ Vẽ bounding box quanh khuôn mặt được phát hiện
- ✅ Hiển thị kết quả so sánh trực quan

#### 2. **Real-time Attendance System**
- ✅ Nhận diện khuôn mặt từ webcam real-time
- ✅ Tự động phát hiện và nhận dạng nhiều người
- ✅ Phân biệt người đã biết và người lạ
- ✅ Hệ thống điểm danh tự động
- ✅ Độ chính xác cao với ngưỡng 0.45

### 🖐️ Hand Tracking Projects

#### 1. **Hand Detection Module**
- ✅ Phát hiện và theo dõi tối đa 2 bàn tay
- ✅ Xác định 21 điểm mốc (landmarks) trên mỗi bàn tay
- ✅ Vẽ các điểm nối giữa các khớp ngón tay
- ✅ API đơn giản, dễ tích hợp

#### 2. **Finger Counting Application**
- ✅ Đếm số ngón tay được giơ lên (0-5)
- ✅ Hiển thị hình ảnh tương ứng với số ngón tay
- ✅ Xử lý tốt cho cả tay trái và tay phải
- ✅ Độ nhạy cao với detectionCon = 0.75

---

## 🛠️ Công nghệ sử dụng

| Thư viện | Mục đích | Phiên bản |
|----------|----------|-----------|
| **OpenCV** | Xử lý ảnh và video | 4.x+ |
| **MediaPipe** | Hand tracking và pose detection | Latest |
| **face_recognition** | Nhận diện khuôn mặt | Latest |
| **NumPy** | Tính toán ma trận | 1.x+ |

---

## 📥 Cài đặt

### Yêu cầu hệ thống

- Python 3.8 trở lên
- Webcam (cho các tính năng real-time)
- RAM tối thiểu: 4GB
- Hệ điều hành: Windows/macOS/Linux

### Các bước cài đặt

1. **Clone repository**
```bash
git clone https://github.com/FirstKhoi/ComputerVisionWIthOpenCV.git
cd ComputerVisionWIthOpenCV
```

2. **Tạo môi trường ảo (khuyến nghị)**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. **Cài đặt dependencies**
```bash
pip install opencv-python
pip install mediapipe
pip install face-recognition
pip install numpy
```

---

## 🚀 Sử dụng

### 📸 Face Recognition

#### Basic Face Recognition
```bash
cd FaceIdProjects
python basic.py
```

**Lưu ý:** Đặt ảnh so sánh trong thư mục `ImageBasics/`

#### Attendance System
```bash
cd FaceIdProjects
python attendance.py
```

**Cách sử dụng:**
1. Đặt ảnh các thành viên trong thư mục `ImgAttendance/`
2. Tên file ảnh sẽ là tên người đó (ví dụ: `JohnDoe.jpg`)
3. Chạy chương trình và webcam sẽ tự động nhận diện

**Điều khiển:**
- Nhấn `Q` để thoát

### 🖐️ Hand Tracking

#### Hand Detection Demo
```bash
cd HandTracking
python handTracking.py
```

#### Finger Counting
```bash
cd HandTracking
python fingerCouting.py
```

**Cách sử dụng:**
1. Đặt hình ảnh số ngón tay trong thư mục `fingerImg/`
2. Giơ tay trước camera
3. Chương trình sẽ tự động đếm số ngón tay

**Điều khiển:**
- Nhấn `Q` để thoát

---

## 📁 Cấu trúc thư mục

```
ComputerVisionWIthOpenCV/
│
├── FaceIdProjects/
│   ├── basic.py                 # So sánh khuôn mặt cơ bản
│   ├── attendance.py            # Hệ thống điểm danh
│   ├── ImageBasics/             # Ảnh cho basic demo
│   └── ImgAttendance/           # Ảnh database cho điểm danh
│
├── HandTracking/
│   ├── handTracking.py          # Module hand detection
│   ├── fingerCouting.py         # Ứng dụng đếm ngón tay
│   └── fingerImg/               # Hình ảnh hiển thị số ngón
│
├── .gitignore
├── .gitattributes
└── README.md
```

---

## 🎥 Demo

### Face Recognition System
```
✓ Phát hiện khuôn mặt trong webcam
✓ Nhận diện người đã biết (hiển thị tên - box màu xanh)
✓ Phát hiện người lạ (hiển thị "Unknown" - box màu đỏ)
✓ Hiển thị FPS real-time
```

### Hand Tracking System
```
✓ Theo dõi 21 điểm mốc trên bàn tay
✓ Vẽ các đường nối giữa các khớp ngón
✓ Đếm chính xác 0-5 ngón tay
✓ Hiển thị số ngón với overlay image
```

---

## 🎨 Tùy chỉnh

### Hand Detector Parameters
```python
detector = handDetector(
    mode=False,           # Static image mode (False = Video)
    maxHands=2,           # Số lượng bàn tay tối đa
    complexity=1,         # Độ phức tạp model (0-1)
    detectionCon=0.5,     # Ngưỡng phát hiện (0-1)
    trackCon=0.5          # Ngưỡng tracking (0-1)
)
```

### Face Recognition Threshold
```python
# Trong attendance.py, dòng 47
if matches[matchIndex] and faceDis[matchIndex] < 0.45:
    # Giảm giá trị để tăng độ chính xác (ít false positive)
    # Tăng giá trị để tăng độ nhạy (ít false negative)
```

---

## 🤝 Đóng góp

Mọi đóng góp đều được chào đón! Nếu bạn muốn cải thiện project:

1. Fork repository
2. Tạo branch mới (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Mở Pull Request

---

## 📝 TODO

- [ ] Thêm hệ thống lưu lịch sử điểm danh
- [ ] Tích hợp database cho attendance system
- [ ] Thêm gesture recognition
- [ ] Tối ưu hiệu suất cho low-end devices
- [ ] Thêm GUI với Tkinter/PyQt
- [ ] Hỗ trợ multiple camera

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👤 Tác giả

**FirstKhoi**

- GitHub: [@FirstKhoi](https://github.com/FirstKhoi)
- Project Link: [ComputerVisionWIthOpenCV](https://github.com/FirstKhoi/ComputerVisionWIthOpenCV)

---

## 🙏 Acknowledgments

- [OpenCV Documentation](https://docs.opencv.org/)
- [MediaPipe Solutions](https://google.github.io/mediapipe/)
- [face_recognition Library](https://github.com/ageitgey/face_recognition)
- Cảm ơn cộng đồng Computer Vision Việt Nam

---

<div align="center">

**⭐ Nếu project hữu ích, hãy cho một Star nhé! ⭐**

Made with ❤️ by FirstKhoi

</div>
