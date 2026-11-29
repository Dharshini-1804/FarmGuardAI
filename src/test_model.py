import torch
from model import create_model

print("Loading FarmGuardAI model...")

model = create_model(num_classes=23)

dummy_input = torch.randn(2, 3, 224, 224)

with torch.no_grad():
    output = model(dummy_input)

print("Output shape:", output.shape)
print("Number of classes:", output.shape[1])
print("Model is working successfully!")