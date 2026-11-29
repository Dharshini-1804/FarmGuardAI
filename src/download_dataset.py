
from huggingface_hub import snapshot_download

print("Starting FarmGuardAI dataset download...")

dataset_path = snapshot_download(
    repo_id="EdManZoeTech/plant-disease-detection",
    repo_type="dataset",
    local_dir="data/plantvillage"
)

print("\nDataset downloaded successfully!")
print("Location:", dataset_path)
