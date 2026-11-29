from PIL import Image
from .predict import predict_image

image_path = input("Enter the plant image path: ")

image = Image.open(image_path)

disease, confidence = predict_image(image)

print("\nFarmGuardAI Prediction")
print("----------------------")
print("Disease:", disease)
print(f"Confidence: {confidence:.2f}%")
