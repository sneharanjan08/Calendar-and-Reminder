# 📆 Calendar & Reminder App

A simple yet powerful **Calendar & Reminder** system — available in both **web** (HTML/CSS/JS) and **Python CLI** versions.  
You can add, view, and manage reminders easily. Data is stored locally (browser LocalStorage or JSON file).

---

## 🌐 Web Version (`index.html`)

### 💡 Features
- Beautiful modern teal UI with glassmorphism and animations.  
- Interactive monthly calendar with previous/next navigation.  
- Add and view reminders for any date.  
- Highlights reminder dates visually on the calendar.  
- Stores data locally in the browser (no backend needed).  

> 📍 Just open `index.html` in your browser to start using it instantly.

---

## 🐍 Python Version (`main.py`)

### 💡 Features
- Command-line interface to browse months and manage reminders.  
- Options to:
  - Add reminders
  - View today’s reminders
  - View all reminders
  - Start a live reminder service (prints alerts every minute)
- Stores data in `reminders.json` for persistence.

> Run the app using:
```bash
python main.py
🧩 Data Storage
Reminders are stored in:

Web App: Browser LocalStorage

Python App: reminders.json

Example JSON structure:

json
Copy code
{
  "2025-08-18": ["Birthday"],
  "2025-08-19": ["Meeting"]
}
🖥️ Tech Stack
Frontend: HTML, CSS, JavaScript
🎨 UI Preview
The web version features a sleek teal-themed glassmorphic interface with smooth shadows and gradients for better UX.
Backend (CLI): Python

Storage: LocalStorage / JSON
