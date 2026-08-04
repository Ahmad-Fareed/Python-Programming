<div align="center">

# 🐍 Python Programming

### A Collection of Python Projects — From AI-Powered Apps to Fun Automation

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-Web_Framework-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![GitHub](https://img.shields.io/badge/Made_with-❤️-red?style=for-the-badge)](https://github.com/Ahmad-Fareed)

<br/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=3776AB&center=true&vCenter=true&random=false&width=600&lines=AI+Career+Copilot+🤖;NER+Generator+🏷️;Robo+Speaker+🔊;Building+Cool+Stuff+with+Python+🚀" alt="Typing SVG" />

</div>

<br/>

---

## 🌟 About

> **This repository is a curated collection of Python projects** that showcase various domains of software development — from **AI-powered career tools** and **Natural Language Processing** to **text-to-speech automation**. Each project is designed to solve real-world problems while demonstrating modern Python practices.

Whether you're a beginner exploring Python or an experienced developer looking for inspiration, there's something here for you! 🎯

---

## 📑 Table of Contents

| # | Project | Description | Tech Stack |
|:-:|---------|-------------|:----------:|
| 1 | [🤖 AI Career Copilot](#-ai-career-copilot) | AI-powered career guidance platform | Flask, SQLAlchemy, Gemini AI |
| 2 | [🏷️ NER Generator](#️-ner-generator) | Named Entity Recognition web app | Flask, HuggingFace API, BERT |
| 3 | [🔊 Robo Speaker](#-robo-speaker) | Text-to-Speech automation tool | pyttsx3, Platform Detection |

---

## 🤖 AI Career Copilot

<table>
<tr>
<td width="60%">

### 🎯 What it does
An **AI-powered career guidance platform** that helps users navigate their professional journey. Upload your resume, get personalized career advice, and track your progress over time.

### ✨ Key Features
- 🔐 **User Authentication** — Secure signup/login with session management
- 📄 **Resume Parsing** — Supports PDF & DOCX file uploads
- 🧠 **AI-Powered Analysis** — Leverages Google Gemini for intelligent career insights
- 📊 **Interactive Dashboard** — Track career progress and recommendations
- 📜 **History Tracking** — View past analyses including skills, roadmaps & more

### 🛠️ Tech Stack
`Flask` `SQLAlchemy` `Google Gemini API` `PyPDF2` `python-docx` `MySQL`

</td>
<td width="40%">

```
AI Career Copilot/
├── 📄 app.py          # Flask routes & main app
├── 🗄️ db.py           # Database configuration
├── 📦 model.py        # SQLAlchemy models
└── 🎨 templates/
    ├── base.html       # Base layout
    ├── login.html      # Login page
    ├── signup.html      # Registration
    ├── dashboard.html   # Main dashboard
    └── history.html     # Analysis history
```

</td>
</tr>
</table>

---

## 🏷️ NER Generator

<table>
<tr>
<td width="60%">

### 🎯 What it does
A **Named Entity Recognition (NER)** web application that extracts and classifies entities like **people**, **organizations**, **locations**, and more from any text input — powered by HuggingFace's BERT model.

### ✨ Key Features
- 🏷️ **Entity Extraction** — Identifies persons, organizations, locations & miscellaneous entities
- 🤗 **HuggingFace Integration** — Uses `dslim/bert-base-NER` model via API
- 🔐 **User System** — Registration & login with JSON-based storage
- 📊 **Confidence Scores** — Shows accuracy percentage for each detected entity
- 🎨 **Clean Web UI** — Simple, intuitive interface for text analysis

### 🛠️ Tech Stack
`Flask` `HuggingFace Inference API` `BERT NER` `JSON Database`

</td>
<td width="40%">

```
NER_Genrator/
├── 🌐 api.py          # HuggingFace API integration
├── 🗄️ db.py           # JSON-based user database
├── 📄 ner_app.py      # Flask app & routes
├── 📋 users.json      # User data storage
└── 🎨 templates/
    ├── login.html      # Login page
    ├── register.html   # Registration page
    ├── profile.html    # User profile
    └── ner.html        # NER analysis page
```

</td>
</tr>
</table>

---

## 🔊 Robo Speaker

<table>
<tr>
<td width="60%">

### 🎯 What it does
A fun **Text-to-Speech automation tool** that converts your text input into spoken words. Features cross-platform support with automatic detection of macOS (`say` command) and Windows/Linux (`pyttsx3`).

### ✨ Key Features
- 🗣️ **Text-to-Speech** — Convert any text to natural-sounding speech
- 🖥️ **Cross-Platform** — Automatic OS detection (macOS / Windows / Linux)
- 🔄 **Interactive Loop** — Continuous input until you quit
- ⚡ **Lightweight** — Minimal dependencies, instant setup

### 🛠️ Tech Stack
`pyttsx3` `platform` `macOS say command`

</td>
<td width="40%">

```
Project1-Robo Speaker/
└── 🔊 speaker.py     # Main TTS application
```

### 🚀 Quick Start
```bash
cd "Project1-Robo Speaker"
python speaker.py
# Type anything → hear it spoken!
# Type 'q' to quit
```

</td>
</tr>
</table>

---

## 🚀 Getting Started

### Prerequisites

```bash
# Make sure you have Python 3.10+ installed
python --version
```

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/Ahmad-Fareed/Python-Programming.git

# 2. Navigate into the project
cd Python-Programming

# 3. Create a virtual environment
python -m venv .venv

# 4. Activate it
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 5. Install dependencies for the project you want to run
pip install flask sqlalchemy PyPDF2 python-docx pyttsx3
```

---

## 🔑 Environment Variables

Some projects require environment variables. Create a `.env` file in the respective project directory:

#### AI Career Copilot
```env
DATABASE_URL=mysql+pymysql://user:password@host:port/database
```

#### NER Generator
```env
HF_API_TOKEN=your_huggingface_api_token_here
```

> 💡 **Tip:** Get a free HuggingFace API token at [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

---

## 📂 Repository Structure

```
Python-Programming/
│
├── 🤖 AI Career Copilot/          # AI-powered career guidance platform
│   ├── app.py                      # Main Flask application
│   ├── db.py                       # Database engine & session
│   ├── model.py                    # SQLAlchemy ORM models
│   └── templates/                  # Jinja2 HTML templates
│
├── 🏷️ NER_Genrator/               # Named Entity Recognition app
│   ├── api.py                      # HuggingFace API client
│   ├── db.py                       # JSON-based user store
│   ├── ner_app.py                  # Flask app & auth routes
│   ├── users.json                  # User data
│   └── templates/                  # Web interface templates
│
├── 🔊 Project1-Robo Speaker/      # Text-to-Speech tool
│   └── speaker.py                  # Cross-platform TTS
│
├── .gitignore                      # Git ignore rules
└── README.md                       # You are here! 📍
```

---

## 🧰 Tech Stack Overview

<div align="center">

| Category | Technologies |
|:--------:|:------------|
| **Language** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) |
| **Web Framework** | ![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white) |
| **Database** | ![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white) ![JSON](https://img.shields.io/badge/JSON-000000?style=flat-square&logo=json&logoColor=white) |
| **ORM** | ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white) |
| **AI / ML** | ![HuggingFace](https://img.shields.io/badge/HuggingFace-FFD21E?style=flat-square&logo=huggingface&logoColor=black) ![Google Gemini](https://img.shields.io/badge/Gemini_AI-4285F4?style=flat-square&logo=google&logoColor=white) |
| **NLP** | ![BERT](https://img.shields.io/badge/BERT_NER-FF6F00?style=flat-square&logo=tensorflow&logoColor=white) |
| **TTS** | ![pyttsx3](https://img.shields.io/badge/pyttsx3-008080?style=flat-square&logo=python&logoColor=white) |

</div>

---

## 🤝 Contributing

Contributions are what make the open-source community amazing! Any contributions you make are **greatly appreciated** 💖

```
1. 🍴 Fork the Project
2. 🌿 Create your Feature Branch    →  git checkout -b feature/AmazingFeature
3. 💾 Commit your Changes           →  git commit -m 'Add some AmazingFeature'
4. 📤 Push to the Branch            →  git push origin feature/AmazingFeature
5. 🔃 Open a Pull Request
```

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

<div align="center">

**Ahmad Fareed**

[![GitHub](https://img.shields.io/badge/GitHub-Ahmad--Fareed-181717?style=for-the-badge&logo=github)](https://github.com/Ahmad-Fareed)

</div>

---

## ⭐ Show Your Support

If you found this project helpful or interesting, please consider giving it a **star** ⭐

It motivates me to keep building and sharing more projects! 🚀

---

<div align="center">

### 🐍 Happy Coding! 🐍

<br/>

**[⬆ Back to Top](#-python-programming)**

<br/>

<sub>Built with ❤️ by <a href="https://github.com/Ahmad-Fareed">Ahmad Fareed</a></sub>

</div>
