
import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image
from pathlib import Path

from .class_names import CLASS_NAMES

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "farmguard_resnet18.pth"

DEVICE = torch.device("cpu")

SUPPORTED_CROPS = [
    "Apple",
    "Corn (maize)",
    "Pepper bell",
    "Potato",
    "Tomato"
]

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

# Load trained model
model = models.resnet18(weights=None)
model.fc = nn.Linear(model.fc.in_features, 23)

model.load_state_dict(
    torch.load(MODEL_PATH, map_location=DEVICE)
)

model.to(DEVICE)
model.eval()


def predict_image(image):

    image = image.convert("RGB")

    image_tensor = transform(image).unsqueeze(0).to(DEVICE)

    with torch.no_grad():
        outputs = model(image_tensor)
        probabilities = torch.softmax(outputs, dim=1)

        confidence, predicted = torch.max(
            probabilities, dim=1
        )

    class_id = predicted.item()

    disease_name = CLASS_NAMES[class_id]
    confidence_score = confidence.item() * 100

    return disease_name, confidence_score


def get_crop_name(disease_name):

    if "___" in disease_name:
        crop = disease_name.split("___")[0]
    else:
        crop = disease_name.split("__")[0]

    crop = crop.replace("_", " ")

    if crop == "Corn (maize)":
        return "Corn"

    if crop == "Pepper bell":
        return "Pepper"

    return crop
