# 🩺 ASHA GPT – AI-Powered Medical Voice Assistant

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Ollama](https://img.shields.io/badge/Ollama-LLM-green)
![Whisper](https://img.shields.io/badge/OpenAI-Whisper-red)
![Speech Recognition](https://img.shields.io/badge/Speech-to-Text-AI-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

**An AI-powered multilingual healthcare assistant designed to support ASHA workers and rural patients through voice-based interaction.**

</div>

---

## 📌 Overview

**ASHA GPT** is an AI-powered medical voice assistant that helps patients communicate naturally using their voice instead of filling out lengthy medical forms. The system is designed to simplify healthcare accessibility in rural and semi-urban areas while reducing the paperwork burden on ASHA (Accredited Social Health Activist) workers.

Patients can speak in **Hindi or English**, and the assistant automatically converts speech into text using **OpenAI Whisper**. The patient's symptoms are then analyzed using a locally running **Ollama Large Language Model**, which provides preliminary healthcare guidance and organizes patient information for ASHA workers.

> **Note:** ASHA GPT is intended for preliminary guidance only and is **not a replacement for professional medical diagnosis or emergency care.**

---

# ✨ Features

- 🎤 Voice-based patient interaction
- 🌐 Supports both **Hindi** and **English**
- 📝 Speech-to-Text using **OpenAI Whisper**
- 🤖 AI-powered medical guidance using **Ollama LLM**
- 📋 Automatically collects patient symptoms
- 📂 Reduces manual paperwork for ASHA workers
- ⚡ Fast and intuitive interface
- 💻 Works locally with Ollama
- 🔒 Privacy-friendly architecture (local LLM support)
- 📄 Structured patient information generation

---

# 🏗️ System Architecture

```
Patient Voice
      │
      ▼
OpenAI Whisper
(Speech → Text)
      │
      ▼
Language Detection
(Hindi / English)
      │
      ▼
Patient Symptom Extraction
      │
      ▼
Ollama LLM
      │
      ▼
Medical Guidance
      │
      ▼
Patient Summary for ASHA Worker
```

---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend Development |
| Whisper | Speech-to-Text |
| Ollama | Local Large Language Model |
| Llama 3 / Mistral | Medical Guidance |
| Streamlit / Flask | User Interface |
| SpeechRecognition | Voice Input |
| PyAudio | Microphone Access |

---

# 🚀 How It Works

### Step 1

The patient opens the application and speaks naturally.

Example:

> "मुझे पिछले दो दिनों से बुखार है और गले में दर्द है।"

or

> "I have been experiencing fever and sore throat for the last two days."

---

### Step 2

OpenAI Whisper converts the spoken audio into accurate text while supporting both Hindi and English.

---

### Step 3

The extracted symptoms are sent to the Ollama Large Language Model running locally.

---

### Step 4

The LLM analyzes the patient's symptoms and generates:

- Possible health concerns
- Basic healthcare guidance
- Recommended precautions
- Whether medical consultation is advised

---

### Step 5

The system generates a structured patient summary that ASHA workers can easily review without manually filling extensive paperwork.

---

# 📁 Project Structure

```
ASHA-GPT/
│
├── app.py
├── requirements.txt
├── whisper_module.py
├── ollama_chat.py
├── voice_input.py
├── patient_summary.py
├── static/
├── templates/
├── assets/
├── README.md
└── LICENSE
```

---

# 💡 Use Cases

- Rural Healthcare
- Primary Health Centers
- Community Clinics
- Telemedicine
- ASHA Worker Assistance
- Patient Screening
- Healthcare Awareness

---

# 🌍 Benefits

### For Patients

- Speak naturally instead of typing
- Supports Hindi and English
- Easy to use
- Faster healthcare assistance

### For ASHA Workers

- Reduces paperwork
- Saves time
- Automatically documents patient information
- Improves patient management

### For Healthcare System

- Faster patient screening
- Better documentation
- Increased accessibility
- Digital healthcare support

---

# ⚙️ Installation

```bash
git clone https://github.com/yourusername/ASHA-GPT.git

cd ASHA-GPT

pip install -r requirements.txt
```

Install Ollama

```bash
ollama pull llama3
```

Run

```bash
python app.py
```

---

# Future Improvements

- 📱 Android application
- 🏥 Hospital Management System integration
- 🌍 Support for additional Indian languages
- 📄 PDF medical report generation
- ☁️ Cloud deployment
- 🧠 Fine-tuned medical LLM
- 📊 Patient history tracking
- 📍 Nearby hospital recommendations

---

# Disclaimer

ASHA GPT is intended for informational and preliminary healthcare guidance only. It should not be used as a substitute for professional medical advice, diagnosis, or treatment. Users should consult qualified healthcare professionals for medical emergencies or clinical decisions.

---

# 👨‍💻 Author

**Naman Kumar**

B.Tech CSE (AI & ML)

Passionate about AI, Machine Learning, Healthcare Technology, and Building Real-World AI Applications.

---

⭐ If you found this project useful, consider giving it a star!
