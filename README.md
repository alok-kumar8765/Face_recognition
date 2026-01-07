# 🧠 CBT Face Recognition & Liveness Verification System

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Django](https://img.shields.io/badge/Django-4.x-green)
![OpenCV](https://img.shields.io/badge/OpenCV-enabled-orange)
![Face Recognition](https://img.shields.io/badge/Face%20Recognition-dlib-red)
![Status](https://img.shields.io/badge/Status-Active-success)
![Contributions](https://img.shields.io/badge/Contributions-Welcome-brightgreen)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

> 🔐 **A secure CBT (Computer Based Test) candidate verification system using Face Recognition + Liveness Detection (Blink & Head Movement)**  
> Designed for **exam halls, proctoring systems, and identity verification** use-cases.

---

## 🌟 Why This Project?

Traditional CBT exams suffer from:
- Impersonation
- Photo spoofing
- Video replay attacks

This project solves that by combining:
- ✅ Face recognition
- 👁️ Blink detection
- 🔄 Head movement liveness
- 🧩 Modular & optional security layers

> **Built step-by-step from scratch using Python + Django.**

---

## ⭐ If You Find This Useful

👉 **Please give this repo a ⭐ star**  
👉 **Fork it & contribute**  
👉 **Use it in real exam / verification systems**

---

## 📚 Table of Contents

<details>
<summary>Click to expand</summary>

- [Features](#-features)
- [Project Architecture](#-project-architecture)
- [Tech Stack](#-tech-stack)
- [Installation Guide](#-installation-guide)
- [Phase-wise Development Journey](#-phase-wise-development-journey)
- [Application Flow](#-application-flow)
- [API Endpoints](#-api-endpoints)
- [Liveness Detection Explained](#-liveness-detection-explained)
- [Folder Structure](#-folder-structure)
- [How to Run](#-how-to-run)
- [Screens & UI](#-screens--ui)
- [Security Notes](#-security-notes)
- [Future Enhancements](#-future-enhancements)
- [Contribution Guide](#-contribution-guide)
- [License](#-license)

</details>

---

## ✨ Features

- 📝 Candidate Registration with Photo
- 🧬 Face Encoding Storage (Secure)
- 📷 Live Webcam Face Capture
- 👁️ Blink Detection (Liveness)
- 🔄 Head Movement Detection (Liveness)
- 🧩 Modular Design (Enable/Disable Features)
- 🛡️ Anti-Spoofing Ready
- 🎨 Clean, Exam-Style UI
- 📦 Django-based Scalable Backend

---

## 🏗 Project Architecture

```

Registration → Face Encoding Stored
↓
Exam Login Page
↓
Webcam Live Capture
↓
Liveness (Blink + Head Move)
↓
Face Matching
↓
✅ Exam Allowed / ❌ Denied

````

---

## 🛠 Tech Stack

| Layer | Technology |
|-----|-----------|
| Backend | Python, Django |
| Face Recognition | dlib, face_recognition |
| Image Processing | OpenCV |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite (can scale to PostgreSQL) |

---

## ⚙️ Installation Guide

<details>
<summary>Click to expand</summary>

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/alok-kumar8765/Face_recognition.git
cd Face_recognition
````

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Apply Migrations

```bash
python manage.py migrate
```

### 5️⃣ Run Server

```bash
python manage.py runserver
```

</details>

---

## 🧩 Phase-Wise Development Journey

<details>
<summary>Click to expand</summary>

### ✅ Phase 1 — Django Project Setup

* Project & apps created
* Candidate model designed
* Media handling enabled

### ✅ Phase 2 — Candidate Registration

* Upload photo
* Extract face encoding
* Store securely using pickle

### ✅ Phase 3 — Basic Face Verification

* Webcam capture
* Face matching using Euclidean distance

### ✅ Phase 4 — Modular Refactor

* Separated services, views, liveness modules
* Clean scalable architecture

### ✅ Phase 5 — Liveness Detection

* 👁️ Blink detection (EAR method)
* 🔄 Head movement detection (nose landmark shift)
* Combined + optional flows

</details>

---

## 🔁 Application Flow

1. Candidate registers with photo
2. Face encoding stored securely
3. Candidate appears for exam
4. Live webcam feed starts
5. Blink + head movement checked
6. Face matched against stored encoding
7. Exam access granted or denied

---

## 🔌 API Endpoints

| Endpoint               | Purpose                |
| ---------------------- | ---------------------- |
| `/register/`           | Candidate Registration |
| `/exam/verify/`        | Legacy face verify     |
| `/exam/face-only/`     | Face only              |
| `/exam/liveness-only/` | Liveness only          |
| `/exam/face-liveness/` | Face + Liveness        |

---

## 🧠 Liveness Detection Explained

<details>
<summary>Click to expand</summary>

### 👁️ Blink Detection

* Uses Eye Aspect Ratio (EAR)
* Detects real eye closure
* Prevents photo spoofing

### 🔄 Head Movement

* Tracks nose landmark X-axis
* Requires left + right movement
* Prevents video replay

✔ No ML training required
✔ Fast & reliable
✔ Works on low-end webcams

</details>

---

## 📁 Folder Structure

```
exam/
├── views/
│   ├── legacy.py
│   ├── face_only.py
│   ├── liveness_only.py
│   ├── face_with_liveness.py
├── liveness/
│   ├── blink.py
│   ├── head_move.py
├── services/
│   ├── face_matcher.py
│   ├── image_decoder.py
├── templates/exam/
├── static/exam/style.css
```

---

## ▶️ How to Run

* Register candidate → `/register/`
* Legacy verify → `/exam/verify/`
* Face only → `/exam/face-only/`
* Liveness only → `/exam/liveness-only/`
* Secure exam login → `/exam/face-liveness/`

---

## 🎨 Screens & UI

* Modern exam-style UI
* Responsive webcam feed
* Status messages (success / error)
* Shared CSS across all pages

---

## 🔐 Security Notes

⚠️ This is a **demo / educational base**
For production:

* Use HTTPS
* Encrypt encodings
* Add rate limiting
* Add session locking
* Use PostgreSQL
* Enable audit logs

---

## 🚀 Future Enhancements

* 🎯 Random liveness challenges
* 📸 Screenshot on failure
* 📊 Admin dashboard
* 📱 Android app integration
* 🧠 AI anti-spoof models
* 🧪 Unit & load testing

---

## 🤝 Contribution Guide

We ❤️ contributions!

* Fork the repo
* Create a feature branch
* Write clean, documented code
* Submit a PR

> Beginners welcome — this project is **learning-friendly**.

---

## 📄 License

This project is licensed under the **MIT License**.
You are free to use, modify, and distribute.

---

### ⭐ Don’t forget to STAR the repository!

It motivates further development and improvements 🙌

```

---
