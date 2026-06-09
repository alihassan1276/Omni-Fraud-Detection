# 🛡️ Omni Fraud Detection System

The **Omni Fraud Detection System** is a state-of-the-art web application designed to detect digital manipulation, forgery, and synthetic media using advanced AI-powered forensic analysis.

Powered by **Google Gemini 3.5 Flash AI**, the system acts as an expert digital forensic analyst capable of identifying subtle anomalies in images and documents.

---

## 🚀 Features

- 🔍 Detects forged and manipulated documents
- 🪪 KYC / Identity verification (IDs, passports, etc.)
- 🎭 Synthetic media & deepfake detection
- 🧠 AI-powered forensic reasoning
- 📊 Confidence scoring system
- ⚡ Fast and automated analysis

---

## 🧩 Analysis Modules

### 1. Document Forgery Detection
Analyzes financial records, invoices, and official documents for:
- Font tampering
- Layout inconsistencies
- Edited or fake content

### 2. KYC / Identity Fraud Detection
Validates identity documents such as:
- Passports
- CNIC / ID cards
- Driver’s licenses

Detects:
- Presentation attacks
- Photo swapping
- Data inconsistencies

### 3. Synthetic Media Detection
Identifies AI-generated or deepfake images by analyzing:
- Lighting inconsistencies
- Facial structure anomalies
- AI artifact patterns

---

## 🛠️ Tech Stack

- Frontend: Web Application (React / HTML / CSS depending on implementation)
- Backend: Python (Flask)
- AI Engine: Google Gemini 3.5 Flash
- Image Processing: Computer Vision techniques

---

## 📦 How It Works

1. User uploads an image
2. Selects analysis module (Document / KYC / Synthetic Media)
3. AI model scans for micro-anomalies
4. System returns:
   - Verdict: **Authentic** or **Fraudulent**
   - Confidence Score
   - Detailed forensic explanation

---

## 🖥️ Getting Started

```bash
# Clone the repository
git clone https://github.com/USERNAME/REPO_NAME.git

# Move into project directory
cd omni-fraud-detection

# Install dependencies
npm install   # or pip install -r requirements.txt

# Modify secrets.toml with your API Key

# Run the app
npm start     # or python app.py
