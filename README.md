# 🌾 Amar Krishi Bot (আমার কৃষি বট)
**An AI-Powered Bengali Crop Disease Diagnosis & Agricultural Advisory Telegram Bot for Rural Farmers**

---

## 📌 Overview & Problem Statement
In rural Bangladesh, millions of smallholder farmers face significant crop losses due to delayed identification of plant diseases. Language barriers, lack of immediate access to agricultural extension officers, and reliance on unverified local pesticide advice often worsen the situation.

**Amar Krishi Bot** bridges this gap by providing an accessible, low-bandwidth **Multimodal AI assistant** directly inside Telegram. Farmers (or their family members) simply snap a photo of an affected crop leaf, and the bot diagnoses the disease and delivers actionable, easy-to-understand remedies in **Bengali (বাংলা)** aligned with standard agricultural guidelines.

---

## ✨ Key Features
- **📸 Instant Leaf Disease Detection:** Uses Vision-Language AI models to identify common crop diseases (e.g., rice blast, potato late blight, tomato leaf curl, fungal infections) from smartphone photos.
- **🗣️ Accessible Bengali Advisory:** Explains the disease symptoms, immediate organic/home remedies, and recommended government-approved treatments in simple, jargon-free Bengali.
- **📶 Low-Bandwidth & Zero-Install:** Built on Telegram, requiring no heavy app downloads and functioning smoothly even on weak rural mobile networks (2G/3G).
- **📊 Community Feedback & Impact Tracking:** Built-in user feedback mechanism to evaluate diagnostic helpfulness and continuously improve advisory accuracy.

---

## 🛠️ Tech Stack & Architecture
- **Backend Language:** Python 3
- **Bot Framework:** `python-telegram-bot` / Telegram Bot API
- **AI & Computer Vision:** Multimodal Vision-Language API (Image + Bengali Prompt Engineering)
- **Deployment:** Cloud-hosted 24/7 webhook/polling server

```text
[Farmer's Smartphone]
        │ (Uploads Leaf Photo via Telegram)
        ▼
[Amar Krishi Bot Server (Python)]
        │ (Processes Image + Agricultural Prompt)
        ▼
[Multimodal AI Vision Engine]
        │ (Diagnoses Disease & Generates Bengali Guidance)
        ▼
[Farmer Receives Actionable Remedy in Bengali]
```

---

## 🚀 How to Use
1. Open Telegram and search for **@amar_krishi_2026_bot** (or click [here](https://t.me)).
2. Tap **Start** (`/start`) to initialize the assistant.
3. Take a clear photo of the infected plant leaf and send it to the bot.
4. Receive an instant diagnosis and step-by-step treatment plan in Bengali.

---

## 🌍 Social Impact & Future Roadmap
- **Field Deployment:** Actively shared with local farmers and agricultural communities in Bangladesh to gather real-world diagnostic data.
- **Upcoming Enhancements:**
  - [ ] Voice-note support (Speech-to-Text & Text-to-Speech in Bengali) for farmers with limited literacy.
  - [ ] Automated seasonal pest & weather alert notifications by district.
  - [ ] Empirical evaluation dataset & research paper on rural AI adoption.

---

## 👨‍💻 Author
**Md. Nafiz Ahsan Reza**  
*Aspiring AI Researcher & Student Developer | Bangladesh*  
- GitHub: [@reza45890](https://github.com)
