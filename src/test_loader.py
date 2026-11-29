from plant_dataset import PlantDataset
from torch.utils.data import DataLoader

dataset = PlantDataset(
    "data/plantvillage/data/train-00000-of-00001.parquet"
)

loader = DataLoader(
    dataset,
    batch_size=8,
    shuffle=True
)

images, labels = next(iter(loader))

print("Image batch shape:", images.shape)
print("Label batch shape:", labels.shape)
print("Labels:", labels)
print("Dataset loader working successfully!")