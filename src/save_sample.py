
import pandas as pd
from PIL import Image
from io import BytesIO

file_path = "data/plantvillage/data/test-00000-of-00001.parquet"

df = pd.read_parquet(file_path)

image_bytes = df.iloc[0]["image"]["bytes"]

image = Image.open(BytesIO(image_bytes)).convert("RGB")

image.save("sample_leaf.jpg")

print("Sample plant image saved successfully!")
print("Image size:", image.size)
