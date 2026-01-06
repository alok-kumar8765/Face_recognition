# Face_recognition 👍
We’ll do this **properly, CBT-grade, step-by-step**, **from empty folder → deployed system**.
I’ll **guide every single step** and explain *why* we do it, not just *what* to type.

We’ll move in **clear phases** so nothing feels overwhelming.

---

# 🧠 FINAL TECH STACK (Locked)

You agreed to **A (guided build)**, so here’s what we’ll build step-by-step:

### Backend

* **Python 3.10+**
* **Django**
* `face_recognition` (face embeddings)
* `opencv-python` (camera)
* `dlib` (under the hood)
* SQLite (dev) → PostgreSQL (prod)

### Frontend

* Django templates
* HTML + JS
* Webcam capture using **WebRTC**

### Security

* Face distance threshold
* Multi-frame verification
* Blink-based liveness detection
* Audit logs

### Deployment (Final Phase)

* Linux (Ubuntu)
* Gunicorn + Nginx
* HTTPS
* Camera permissions fixed

---

# 🧩 PHASE BREAKDOWN

We’ll go in this order (do **not skip**):

1️⃣ Environment & tools
2️⃣ Django project creation
3️⃣ Candidate registration (photo upload)
4️⃣ Face encoding storage
5️⃣ Webcam capture (browser)
6️⃣ Face verification logic
7️⃣ Liveness detection (blink)
8️⃣ Exam allow/deny flow
9️⃣ Admin logs & security
🔟 Production deployment

---

# 🚀 PHASE 1 — ENVIRONMENT SETUP (START HERE)

## ✅ Step 1: Install Python (IMPORTANT)

### Check Python

```bash
python --version
```

You **must** have **Python 3.9–3.11**

If not installed:

* Windows → python.org (tick ✅ *Add to PATH*)
* Linux:

```bash
sudo apt install python3 python3-venv python3-pip
```

---

## ✅ Step 2: Create Project Folder

```bash
mkdir cbt_face_exam
cd cbt_face_exam
```

---

## ✅ Step 3: Create Virtual Environment (MANDATORY)

```bash
python -m venv venv
```

Activate it:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

You should see:

```
(venv)
```

---

## ✅ Step 4: Upgrade pip

```bash
pip install --upgrade pip
```

---

## ✅ Step 5: Install Core Dependencies

⚠️ This step is **critical** and sometimes fails — follow carefully.

```bash
pip install django numpy opencv-python face-recognition
```

### If `face-recognition` fails:

**Linux**

```bash
sudo apt install cmake build-essential
pip install dlib
pip install face-recognition
```

---

## ✅ Step 6: Verify Face Library Works

Create `test_face.py`:

```python
import face_recognition
print("Face recognition installed successfully!")
```

Run:

```bash
python test_face.py
```

If this works → **you’re ready for Django**

---
