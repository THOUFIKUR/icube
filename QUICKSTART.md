# SMART ATTENDANCE SYSTEM - Quick Start Guide

## 🚀 Installation (5 Minutes)

### Step 1: Navigate to Project
```bash
cd "d:\anti attendance\Smart_Attendance_System"
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

**Note:** This may take 5-10 minutes. `dlib` installation is the slowest.

### Step 3: Verify Setup
```bash
python verify_setup.py
```

You should see:
```
✅ ALL TESTS PASSED
You can now run: python main.py
```

---

## 🎯 First Run

### Launch Application
```bash
python main.py
```

The GUI will open automatically.

---

## 👤 Add Your First Student

1. Click **"Admin Login"**
2. Enter password: `admin123`
3. Click **"Add New Student"**
4. Fill in:
   - Name: `Test Student`
   - Roll: `TEST001`
5. Click **"Capture Face"** (look at camera)
6. Click **"Save Student"**

✅ Student added! Face saved to `faces/known_faces/TEST001.jpg`

---

## 🎥 Test Manual Mode

1. Click **"Start Manual Mode"**
2. Face the camera
3. Wait for recognition (green box + name)
4. After 15 seconds, camera stops
5. Check Telegram for reports

---

## 📊 View Reports

### In GUI
- Check **"Live Attendance"** table
- See **Present/Absent** counts

### Export Files
- Click **"Export Excel"** → Saved to `attendance/excel_reports/`
- Click **"Export PDF"** → Saved to `attendance/pdf_reports/`

### Telegram
Reports automatically sent:
- **Manual Mode:** After 15 seconds
- **Auto Mode:** At 3:15 PM

---

## 🔧 Build EXE (Optional)

### Install PyInstaller
```bash
pip install pyinstaller
```

### Build
```bash
pyinstaller --onefile --windowed --add-data "faces;faces" --add-data "database;database" --add-data "attendance;attendance" --hidden-import=cv2 --hidden-import=face_recognition --hidden-import=face_recognition_models --collect-all cv2 --collect-all face_recognition_models main.py
```

### Output
- **Location:** `dist/main.exe`
- **Size:** ~400-500 MB
- **Portable:** Copy to any Windows PC

---

## ⚙️ Configuration

### Admin Password
Edit `utils/admin.py`:
```python
default_password = "admin123"  # Change this
```

### Telegram Credentials
Edit `utils/telegram.py`:
```python
token = "YOUR_BOT_TOKEN"
chat_id = "YOUR_CHAT_ID"
```

### Timetable
Edit `utils/scheduler.py`:
```python
PERIODS = {
    1: (time(8, 30), time(9, 20)),  # Modify timings
    # ...
}
```

---

## 🐛 Troubleshooting

### Camera Not Working
```bash
# Test camera
python -c "import cv2; cap = cv2.VideoCapture(0); print('OK' if cap.isOpened() else 'FAIL')"
```

### Face Not Recognized
- Improve lighting
- Face camera directly
- Re-capture face in Admin panel

### Telegram Not Sending
- Check internet connection
- Verify bot token and chat ID
- Check `attendance.log` for errors

### Database Locked
- Close all app instances
- Delete `database/attendance.db-journal`
- Restart app

---

## 📁 Project Structure

```
Smart_Attendance_System/
├── main.py                    # Main application
├── requirements.txt           # Dependencies
├── README.md                  # Full documentation
├── verify_setup.py           # Setup verification
├── .gitignore                # Git ignore rules
│
├── utils/                    # Utility modules
│   ├── camera.py
│   ├── recognition.py
│   ├── liveness.py
│   ├── scheduler.py
│   ├── telegram.py
│   ├── reports.py
│   ├── analytics.py
│   └── admin.py
│
├── database/                 # SQLite database
│   └── attendance.db
│
├── attendance/              # Generated reports
│   ├── daily_records/
│   ├── excel_reports/
│   └── pdf_reports/
│
├── faces/                   # Student faces
│   └── known_faces/
│
└── assets/                  # Application assets
```

---

## 📞 Support

- **Logs:** Check `attendance.log`
- **GUI Logs:** See bottom panel in application
- **Documentation:** See `README.md`

---

## ✅ Features Checklist

- [x] Tkinter GUI
- [x] Face Recognition (3-frame validation)
- [x] Anti-Spoofing (liveness detection)
- [x] Auto Mode (period-based)
- [x] Manual Mode (15 seconds)
- [x] Telegram Integration
- [x] Excel Reports
- [x] PDF Reports
- [x] Analytics Dashboard
- [x] Admin Panel
- [x] Student Management
- [x] Error Handling
- [x] Logging

---

**Team aegisAI** | Built for Hackathon 2026
