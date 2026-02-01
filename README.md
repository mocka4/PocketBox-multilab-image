# 🛡 PocketLabs Academy

**PocketLabs Academy** is a lightweight **Hack The Box–inspired** web security training platform where users can run vulnerable labs locally and practice real‑world web exploitation techniques in a safe environment.

Built with Flask and designed for beginners → intermediate learners who want **hands‑on hacking experience** without heavy infrastructure.

PLEASE INSTALL POCKETBOX FROM PIP TO MAKE ALL TBIS WORK
pip install pocketbox
pip install . 

---

## 🚀 Features

✔ 8 Structured Web Security Labs  
✔ Beginner → Advanced Difficulty  
✔ Local, Isolated Learning Environment  
✔ User Accounts & Score Tracking  
✔ Downloadable Lab Containers (PocketBox)  
✔ Clean Web Interface  
✔ Lightweight & Fast

---

## 🧪 Included Labs

| Lab | Vulnerability | Difficulty |
|-----|--------------|------------|
| SQLi‑101 | SQL Injection | 🟢 Easy |
| XSS‑101 | Cross‑Site Scripting | 🟢 Easy |
| IDOR‑101 | Insecure Direct Object Reference | 🟡 Medium |
| Auth‑101 | Broken Authentication | 🟡 Medium |
| SSRF‑101 | Server-Side Request Forgery | 🟠 Medium |
| Race‑101 | Race Condition | 🔴 Hard |
| Deserialization‑101 | Insecure Deserialization | 🔴 Hard |


---

## 🧠 Who Is This For?

- Cybersecurity students  
- Bug bounty beginners  
- Ethical hacking learners  
- Teachers creating security labs  
- Anyone who prefers **practical learning**

---
pocketbox commands:
pocketbox build
pocketbox run --name<unique name> --fg(foreground)
pocketbox ps
pocketbox inspect <container name>
pocketbox logs <container name>
pocketbox exec <container name> "command"

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/PocketLabs-Academy.git
cd PocketLabs-Academy
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Platform

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📦 Running Individual Labs

Each lab can be downloaded and run inside **PocketBox containers** for isolation.

```bash
cd labs/SQLi-101
pocketbox build
pocketbox run
```


## 🔐 Disclaimer

This project is for **educational purposes only**.  
Do NOT use these techniques on systems you do not own or have permission to test.

---

## ❤️ Author

Developed by **Edwin Mokoena**  
Cybersecurity Enthusiast | Python Developer | Lab Builder

---

## ⭐ Support

If you like this project, give it a star ⭐ on GitHub and share it with other learners!
