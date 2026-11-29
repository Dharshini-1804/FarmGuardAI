
# 🌱 FarmGuardAI – AI-Powered Plant Disease Detection

FarmGuardAI is an AI-based plant leaf disease classification application developed using Deep Learning and Streamlit.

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
- Simple interactive Streamlit interface.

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
- Dataset: Plant Disease Detection
- Test accuracy: 94.71%

The accuracy represents evaluation on the held-out dataset. Real-world field performance may differ.

## 📁 Project Structure

```text
FarmGuardAI/
├── src/
│   ├── class_names.py
│   ├── predict.py
│   └── disease_info.py
├── models/
│   └── farmguard_resnet18.pth
├── data/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add the trained model

Place `farmguard_resnet18.pth` inside the `models` folder.

### 4. Start the application

```bash
python -m streamlit run app.py
```

## 📚 Dataset

Dataset: EdManZoeTech Plant Disease Detection

Source:
https://huggingface.co/datasets/EdManZoeTech/plant-disease-detection

Dataset license: MIT (as stated on the dataset card).

## ⚠️ Disclaimer

FarmGuardAI is an educational AI prototype and not a professional agricultural diagnostic system.

Predictions may be incorrect, particularly on real-world images. Model confidence is not a guarantee of correctness. Consult qualified agricultural experts before making treatment decisions.

## 👩‍💻 Developer

Developed as an Artificial Intelligence and Data Science portfolio project.
## Screenshots

### Application Homepage
![Homepage](screenshots/home.png)

### Disease Prediction
![Prediction](screenshots/prediction.png)

### Disease Information
![Disease Information](screenshots/disease_info.png)

## Model Performance

The FarmGuardAI model was evaluated on a separate test dataset.

- Training Accuracy: 94.22%
- Validation Accuracy: 95.21%
- Test Accuracy: 94.71%
- Macro F1-score: 94.12%
- Weighted F1-score: 94.71%

### Dataset Details
- Training images: 28,580
- Validation images: 3,572
- Testing images: 3,573
- Total classes: 23
- Supported crops: Apple, Corn, Pepper, Potato, and Tomato 