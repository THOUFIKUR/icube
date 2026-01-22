# SMART ATTENDANCE SYSTEM

**Team: aegisAI**

A production-ready Windows desktop application for automated face recognition attendance with period-based scheduling, anti-spoofing, comprehensive reporting, and Telegram notifications.

---

## 📋 Features

✅ **Automated Attendance**
- Period-based face recognition (7 periods per day)
- 10-minute attendance window per period
- Automatic camera control during breaks

✅ **Manual Attendance Mode**
- 15-second quick attendance
- Single-shot marking

✅ **Face Recognition**
- 3-frame consecutive validation
- 0.5 distance threshold for accuracy
- Duplicate prevention (one mark per period)

✅ **Anti-Spoofing**
- Lightweight liveness detection
- Head movement tracking
- Eye openness detection

✅ **Reporting**
- Excel reports (formatted with headers)
- PDF reports (professional layout)
- Analytics dashboard

✅ **Telegram Integration**
- Auto-send reports at 3:15 PM (auto mode)
- Auto-send after manual mode completion
- Retry logic with exponential backoff

✅ **Admin Panel**
- Student management (add/delete/update)
- Face enrollment via camera
- Authentication required

✅ **Robust Error Handling**
- Never crashes on camera failure
- Graceful Telegram failure handling
- Comprehensive logging

---

## 🏗️ Architecture

```
Smart_Attendance_System/
│
├── main.py                    # Main application with Tkinter GUI
├── requirements.txt           # Python dependencies
├── README.md                  # This file
│
├── database/
│   └── attendance.db          # SQLite database
│
├── attendance/
│   ├── daily_records/         # Daily attendance logs
│   ├── excel_reports/         # Generated Excel files
│   └── pdf_reports/           # Generated PDF files
│
├── faces/
│   └── known_faces/           # Student face images (roll.jpg)
│
├── utils/
│   ├── camera.py              # Camera management
│   ├── recognition.py         # Face recognition
│   ├── telegram.py            # Telegram notifications
│   ├── reports.py             # Excel/PDF generation
│   ├── scheduler.py           # Period-based timing
│   ├── liveness.py            # Anti-spoofing
│   ├── analytics.py           # Attendance analytics
│   └── admin.py               # Admin management
│
└── assets/                    # Application assets
```

---

## 🛠️ Technology Stack

- **GUI:** Tkinter
- **Face Recognition:** OpenCV + face_recognition
- **Database:** SQLite3
- **Reports:** openpyxl (Excel), reportlab (PDF)
- **Notifications:** python-telegram-bot
- **Anti-Spoofing:** Lightweight (no ML models)

---

## 📦 Installation

### Prerequisites

- **Python 3.8 or higher**
- **Windows 10/11**
- **Webcam**

### Step 1: Clone/Download

```bash
cd "d:\anti attendance"
```

### Step 2: Install Dependencies

```bash
cd Smart_Attendance_System
pip install -r requirements.txt
```

**Important Notes:**
- ✅ If you see a `dlib` build error, **you can ignore it** - `dlib` is already installed with `face-recognition`
- ✅ The application will work even if `dlib` installation fails
- ⚠️ If `dlib` build fails, it's because it requires CMake compilation (this is normal)

**Alternative Installation (Skip dlib):**
```bash
pip install opencv-python pillow openpyxl reportlab numpy
```

### Step 3: Verify Installation

```bash
python verify_setup.py
```

**Or test manually:**
```bash
python -c "import cv2, face_recognition; print('All dependencies installed successfully')"
```

---

## 🚀 How to Run

### Development Mode

```bash
python main.py
```

The GUI will launch automatically.

---

## 👤 How to Add Students

### Step 1: Admin Login

1. Click **"Admin Login"** button
2. Enter password: `admin123` (default)
3. Click OK

### Step 2: Add Student

1. In Admin Panel, click **"Add New Student"**
2. Enter **Name** and **Roll Number**
3. Click **"Capture Face"**
   - Camera will open for 1 second
   - Face will be captured automatically
4. Click **"Save Student"**

### Step 3: Verify

- Student will appear in the registered students list
- Face image saved to `faces/known_faces/{roll}.jpg`
- Database updated

### Tips for Good Face Capture

✅ **Good lighting** (face clearly visible)  
✅ **Look directly at camera**  
✅ **Remove glasses** (if possible)  
✅ **Neutral expression**  
❌ Avoid shadows on face  
❌ Avoid extreme angles  

---

## 📅 College Timetable

| Period | Time          |
|--------|---------------|
| 1      | 08:30 - 09:20 |
| 2      | 09:20 - 10:10 |
| **Tea Break** | **10:10 - 10:25** |
| 3      | 10:25 - 11:15 |
| 4      | 11:15 - 12:05 |
| **Lunch Break** | **12:05 - 12:45** |
| 5      | 12:45 - 13:35 |
| 6      | 13:35 - 14:25 |
| 7      | 14:25 - 15:15 |

**Attendance Window:** First 10 minutes of each period  
**Camera Auto-Off:** During breaks

---

## 🎯 How to Use

### Auto Mode

1. **Login as admin**
2. **Start during attendance window** (first 10 minutes of period)
3. Click **"Start Auto Mode"**
4. Camera will run for 10 minutes
5. Students face camera to mark attendance
6. Camera stops automatically after window
7. Reports sent to Telegram at **3:15 PM** (end of last period)

### Manual Mode

1. **Login as admin**
2. Click **"Start Manual Mode"**
3. Camera runs for **exactly 15 seconds**
4. Students face camera
5. Camera stops automatically
6. Reports sent to Telegram **immediately**

### Export Reports

1. Click **"Export Excel"** or **"Export PDF"**
2. Files saved to `attendance/excel_reports/` or `attendance/pdf_reports/`
3. File path shown in popup

### View Analytics

1. Click **"View Analytics"**
2. See:
   - Total students
   - Present/Absent counts
   - Attendance rate
   - Most absent students

---

## 📊 Reports Format

### Excel Report

| Name | Roll Number | Date | Period | Time | Status |
|------|-------------|------|--------|------|--------|
| John Doe | 12345 | 2026-01-13 | 1 | 08:32:15 | Present |

### PDF Report

- **Header:** SMART ATTENDANCE SYSTEM - Team aegisAI
- **Info:** Date, Period, Mode
- **Table:** Same as Excel
- **Footer:** Generated timestamp

---

## 📱 Telegram Integration

### Configuration

- **Bot Token:** `8540080603:AAELfMhIY2peaLJl4t7pd3yxTm7gx5-XQTc`
- **Chat ID:** `7714598339`

### Auto-Send Triggers

1. **Auto Mode:** Reports sent at **3:15 PM** (end of Period 7)
2. **Manual Mode:** Reports sent when timer ends (15 seconds)

### Retry Logic

- **3 retries** with exponential backoff (2s, 4s, 8s)
- Failed messages queued for later
- Never crashes app on failure

---

## 🔧 Building Standalone EXE

### Step 1: Install PyInstaller

```bash
pip install pyinstaller
```

### Step 2: Build EXE

```bash
pyinstaller --onefile --windowed ^
  --add-data "faces;faces" ^
  --add-data "database;database" ^
  --add-data "attendance;attendance" ^
  --hidden-import=cv2 ^
  --hidden-import=face_recognition ^
  --hidden-import=face_recognition_models ^
  --hidden-import=PIL ^
  --hidden-import=openpyxl ^
  --hidden-import=reportlab ^
  --collect-all cv2 ^
  --collect-all face_recognition_models ^
  main.py
```

### Step 3: Locate EXE

- **Output:** `dist/main.exe`
- **Size:** ~400-500 MB (includes all dependencies)

### Step 4: Create Portable Package

```bash
mkdir Smart_Attendance_Portable
copy dist\main.exe Smart_Attendance_Portable\
mkdir Smart_Attendance_Portable\faces\known_faces
mkdir Smart_Attendance_Portable\database
mkdir Smart_Attendance_Portable\attendance
```

### Step 5: Test on Clean Machine

1. Copy `Smart_Attendance_Portable` folder to another PC
2. Double-click `main.exe`
3. Application should run without Python installed

---

## ⚠️ Common Errors & Fixes

### Error: dlib build failed during pip install

**Cause:** dlib requires CMake and C++ compiler to build from source  
**Fix:**
1. **Ignore the error** - dlib is already installed with face-recognition
2. **Verify it works:**
   ```bash
   python -c "import face_recognition; print('OK')"
   ```
3. **If still missing:**
   - Download precompiled wheel from: https://github.com/z-mahmud22/Dlib_Windows_Python3.x
   - Install: `pip install dlib-19.24.2-cp310-cp310-win_amd64.whl`

### Error: Camera not found

**Cause:** Camera busy or not connected  
**Fix:**
1. Close other apps using camera (Zoom, Teams, etc.)
2. Check camera in Device Manager
3. Try different USB port

### Error: Face not recognized

**Cause:** Poor lighting or angle  
**Fix:**
1. Improve lighting
2. Face camera directly
3. Remove glasses
4. Re-capture face in Admin panel

### Error: Telegram send failed

**Cause:** Network issue or invalid credentials  
**Fix:**
1. Check internet connection
2. Verify bot token and chat ID
3. Test with `utils/telegram.py` directly
4. Reports will be queued and retried

### Error: Database locked

**Cause:** Multiple instances running  
**Fix:**
1. Close all instances of app
2. Delete `database/attendance.db-journal` if exists
3. Restart app

### Error: ModuleNotFoundError in EXE

**Cause:** Missing hidden imports  
**Fix:**
1. Add `--hidden-import=<module>` to PyInstaller command
2. Use `--collect-all <package>` for complex packages
3. See build command above for complete list

### Error: EXE crashes on startup

**Cause:** Missing DLLs (OpenCV)  
**Fix:**
1. Use `--collect-all cv2` in PyInstaller
2. Install Visual C++ Redistributable on target machine
3. Use `--onedir` instead of `--onefile` for debugging

---

## 🔐 Security Notes

- **Default admin password:** `admin123` (change in `utils/admin.py`)
- **Telegram credentials:** Hardcoded (for hackathon demo)
- **Database:** No encryption (local use only)
- **Face images:** Stored as plain JPG files

**For production:** Implement proper authentication, encryption, and secure credential storage.

---

## 📈 Performance Tips

1. **Face Recognition:**
   - Keep face images < 500KB
   - Use good lighting during capture
   - Limit known faces to < 100 for best performance

2. **Database:**
   - Vacuum database monthly: `sqlite3 attendance.db "VACUUM;"`
   - Archive old attendance records

3. **Reports:**
   - Delete old reports to save disk space
   - Reports are timestamped for easy identification

---

## 🐛 Debugging

### Enable Verbose Logging

Edit `main.py`:
```python
logging.basicConfig(level=logging.DEBUG)  # Change from INFO to DEBUG
```

### Check Logs

- **Console output:** Real-time logs
- **File:** `attendance.log` (in project root)

### Test Individual Modules

```bash
# Test camera
python -c "from utils.camera import CameraManager; cm = CameraManager(); print(cm.initialize())"

# Test face recognition
python -c "from utils.recognition import FaceRecognition; fr = FaceRecognition(); print(fr.load_known_faces())"

# Test Telegram
python -c "from utils.telegram import TelegramNotifier; tn = TelegramNotifier(); print(tn.test_connection())"
```

---

## 📞 Support

For issues or questions:
1. Check logs in `attendance.log`
2. Review error messages in GUI log panel
3. Test individual modules (see Debugging section)

---

## 📄 License

This project is created for **hackathon demonstration** purposes.

---

## 👥 Team

**Team aegisAI**

---

## 🎉 Acknowledgments

- OpenCV for computer vision
- face_recognition library by Adam Geitgey
- Telegram Bot API
- Python community

---

**Built with ❤️ by Team aegisAI**
