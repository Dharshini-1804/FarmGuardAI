import pandas as pd
import torch
from torch.utils.data import Dataset
from PIL import Image
from io import BytesIO
from torchvision import transforms


class PlantDataset(Dataset):

    def __init__(self, file_path):
        self.df = pd.read_parquet(file_path)

        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor()
        ])

    def __len__(self):
        return len(self.df)

    def __getitem__(self, index):
        row = self.df.iloc[index]

        image_bytes = row["image"]["bytes"]

        image = Image.open(BytesIO(image_bytes)).convert("RGB")

        image = self.transform(image)

        label = int(row["label"])

        return image, label