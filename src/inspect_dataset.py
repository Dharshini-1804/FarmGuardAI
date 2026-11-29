from pathlib import Path

folder = Path("data/plantvillage")

for path in folder.rglob("*"):
    if path.is_file():
        print(path.relative_to(folder))