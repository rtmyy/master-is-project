# Install dependencies as needed:
# pip install kagglehub[pandas-datasets]
import kagglehub
from kagglehub import KaggleDatasetAdapter
from pathlib import Path

dataset_dir = kagglehub.dataset_download(
    "rhuebner/human-resources-data-set"
)

print("Files in dataset directory: ",list(Path(dataset_dir).iterdir())[0])

# Set the path to the file you'd like to load
file_path = list(Path(dataset_dir).iterdir())[0].name

# Load the latest version
df = kagglehub.load_dataset(
    KaggleDatasetAdapter.PANDAS,
    "rhuebner/human-resources-data-set",
    file_path,
)

print("First 5 records:", df.head())    
print("Columns:", df.columns)