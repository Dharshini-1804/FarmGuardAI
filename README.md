# 🌱 FarmGuardAI – AI-Powered Plant Disease Detection

FarmGuardAI is an AI-powered plant leaf disease classification application developed using Deep Learning and Streamlit.

The system analyzes uploaded leaf images and predicts possible plant diseases across five crop categories.

## 🎯 Project Objective

To explore how Artificial Intelligence can support early plant disease identification and help users understand possible plant health issues.

## 🌾 Supported Crops

- Apple
- Corn
- Pepper
- Potato
- Tomato

## ✨ Features

- Upload plant leaf images.
- Predict possible plant diseases.
- Display model confidence scores.
- Show confidence warnings.
- Compare selected crop with predicted crop.
- Provide disease descriptions.
- Suggest basic next steps.
- Interactive Streamlit interface.

## 🧠 Technology Stack

- Python
- PyTorch
- Torchvision
- ResNet18
- Streamlit
- Pandas
- Pillow
- Scikit-learn

## 📊 Model Information

- Model architecture: ResNet18
- Number of classes: 23
- Dataset: EdManZoeTech Plant Disease Detection
- Training accuracy: 94.22%
- Validation accuracy: 95.21%
- Test accuracy: 94.71%
- Macro F1-score: 94.12%
- Weighted F1-score: 94.71%

The accuracy represents evaluation on a separate held-out test dataset. Real-world field performance may differ.

## 📁 Project Structure

```text
FarmGuardAI/
├── src/
│   ├── class_names.py
│   ├── predict.py
│   └── disease_info.py
├── models/
│   └── farmguard_resnet18.pth
├── screenshots/
│   ├── home.png
│   ├── prediction.png
│   └── disease_info.png
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🖥️ Screenshots

### Application Homepage

![FarmGuardAI Homepage](screenshots/home.png)

### Disease Prediction

![Disease Prediction](screenshots/prediction.png)

### Disease Information

![Disease Information](screenshots/disease_info.png)

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Dharshini-1804/FarmGuardAI.git
```

### 2. Navigate to the project folder

```bash
cd FarmGuardAI
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the trained model

Place `farmguard_resnet18.pth` inside the `models` folder.

### 5. Start the application

```bash
python -m streamlit run app.py
```

## 📚 Dataset

**Dataset:** EdManZoeTech Plant Disease Detection

**Source:** https://huggingface.co/datasets/EdManZoeTech/plant-disease-detection

**Dataset license:** MIT (as stated on the dataset card).

### Dataset Details

- Training images: 28,580
- Validation images: 3,572
- Testing images: 3,573
- Total classes: 23
- Supported crops: Apple, Corn, Pepper, Potato and Tomato.

## 🌐 Live Application

Try FarmGuardAI here:

https://farmguardai-3rkwyntfb3psbzsxlxfren.streamlit.app/

## ⚠️ Disclaimer

FarmGuardAI is an educational AI prototype and not a professional agricultural diagnostic system.

Predictions may be incorrect, particularly on real-world images. Model confidence is not a guarantee of correctness. Consult qualified agricultural experts before making treatment decisions.

## 👩‍💻 Developer

Developed as an Artificial Intelligence and Data Science portfolio project.