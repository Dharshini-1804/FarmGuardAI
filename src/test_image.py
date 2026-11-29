import pandas as pd
from PIL import Image
from io import BytesIO

file_path = "data/plantvillage/data/train-00000-of-00001.parquet"

df = pd.read_parquet(file_path)

image_data = df.iloc[0]["image"]["bytes"]

image = Image.open(BytesIO(image_data))
image.save("data/sample_leaf.jpg")

print("Image loaded successfully!")
print("Image size:", image.size)
print("Disease label:", df.iloc[0]["label"])