# 🌍 Named Entity Recognizer (NER)

<p align="left">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch"/>
  <img src="https://img.shields.io/badge/Hugging_Face-FFAA00?style=for-the-badge&logo=huggingface&logoColor=white" alt="Hugging Face"/>
  <img src="https://img.shields.io/badge/Gradio-FF7C00?style=for-the-badge&logoColor=white" alt="Gradio"/>
  <img src="https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=Kaggle&logoColor=white" alt="Kaggle"/>
</p>

An advanced NLP application that extracts and classifies key entities from raw text. Built on top of **BERT**, this tool provides a visual density dashboard and highlights entities directly within the text using a premium **Royal Sapphire & Gold** Gradio interface.

![alt text](image.png)

## ✨ Features
- **Token-level Classification**: Detects 4 key entity types: `PER` (Person), `ORG` (Organization), `LOC` (Location), and `MISC` (Miscellaneous).
- **Entity Density Dashboard**: Calculates total entities found and the overall entity density percentage of the submitted text.
- **Visual Highlighting**: Color-coded, inline text highlighting for immediate visual feedback.
- **Premium UI**: Frosted-glass aesthetics with a live performance metrics dashboard.

## 📊 Model Performance
Fine-tuned on the CoNLL-2003 News Wire dataset with excellent generalizability.
- **Overall Micro F1 / Accuracy:** 91.0%
- **Macro F1 Score:** 0.89

![alt text](__results___19_5.png)

| Entity Type | F1 Score |
|-------------|----------|
| 👤 PER (Person) | 0.96 |
| 🌍 LOC (Location) | 0.93 |
| 🏢 ORG (Organization) | 0.88 |
| 🏷️ MISC (Miscellaneous)| 0.79 |

## 🚀 Getting Started
1. Install requirements:
   ```bash
   pip install transformers gradio torch
   ```
2. Run the application:
   ```bash
   python app.py
   ```
3. Open your browser to the local Gradio link provided in the terminal.

## 🔗 Resources
- **Model Weights (Kaggle):** [https://www.kaggle.com/models/abdelhameednasr/named-entity-recognizer-trained-model]
- **Training Code (Kaggle Notebook):** [https://www.kaggle.com/code/abdelhameednasr/named-entity-recognizer-app]
