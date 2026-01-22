# How to Add Student Images by Pasting

## Method 1: Paste Image File Directly

1. **Take a photo** of the student (or use existing photo)
2. **Save the photo** with the student's roll number as filename
   - Example: `107.jpg` for roll number 107
3. **Copy the image file**
4. **Paste it into** `faces/known_faces/` folder
5. **Restart the application** or click "Admin Login" → "Add New Student" → "Save Student" (without capturing)

## Method 2: Use Camera Capture (Current Method)

1. Click "Admin Login"
2. Click "Add New Student"
3. Enter name and roll number
4. Click "Capture Face"
5. Click "Save Student"

## Important Notes

✅ **Image Requirements:**
- Format: JPG, JPEG, or PNG
- Filename: `{roll_number}.jpg` (e.g., `107.jpg`)
- Size: Any size (will be processed automatically)
- Quality: Clear face, good lighting

✅ **After Pasting Image:**
- The image will be automatically loaded when you restart the app
- OR add a dummy student with that roll number to trigger reload

## Quick Test

1. Paste `107.jpg` into `faces/known_faces/`
2. Restart app: `python main.py`
3. Check logs: Should see "Loaded face: 107"
4. Start Manual Mode and test recognition

---

**Folder Location:**
```
d:\anti attendance\Smart_Attendance_System\faces\known_faces\
```

Just paste your images there!
