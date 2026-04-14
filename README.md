---
title: SpamShield Detector
emoji: 🛡️
colorFrom: lime
colorTo: slate
sdk: docker
pinned: false
---

# 🛡️ SpamShield — AI-Powered Mail Detector

This is a production-ready version of the **SpamShield** detector, optimized for Hugging Face Spaces. It uses a fine-tuned **BERT** architecture to classify emails as SPAM or SAFE in real-time.

## 🚀 How to Run on Hugging Face
1. Create a new **Space** on Hugging Face.
2. Select **Docker** as the SDK.
3. Upload all files from this directory.
4. Hugging Face will automatically build the image and serve the application.

## ✨ Features
- **Glassmorphism UI**: Beautiful, modern dashboard with animated backgrounds.
- **Real-time Inference**: Powered by the `transformers` pipeline.
- **Confidence Scoring**: Dynamic confidence level visualization.
- **Scan History**: Persistent log of recent scans (session-based).

## 🛠️ Tech Stack
- **Backend**: Flask (Python)
- **Model**: DistilBERT / RoBERTa (Hugging Face Transformers)
- **Frontend**: Vanilla HTML5, CSS3 (Custom Glassmorphism), JavaScript
- **Deployment**: Docker

Designed by **Azhar Ahmed**.
