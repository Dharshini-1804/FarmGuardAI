import torch.nn as nn
from torchvision import models


def create_model(num_classes=23):

    model = models.resnet18(
        weights=models.ResNet18_Weights.DEFAULT
    )

    # Freeze earlier layers initially
    for param in model.parameters():
        param.requires_grad = False

    # Replace final classification layer
    in_features = model.fc.in_features

    model.fc = nn.Linear(in_features, num_classes)

    return model