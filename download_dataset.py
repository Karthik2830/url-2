"""
Script to download Kaggle dataset
Can be run standalone or will be automatically used by train_models.py
"""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.data_processor import URLDataProcessor
from src.config import KAGGLE_DATASET

def main():
    """Download Kaggle dataset"""
    print("=" * 60)
    print("Kaggle Dataset Downloader")
    print("=" * 60)
    print(f"\nDataset: {KAGGLE_DATASET}")
    print("\nThis script will download the phishing URLs dataset from Kaggle.")
    print("Make sure kagglehub is installed: pip install kagglehub\n")
    
    processor = URLDataProcessor()
    
    try:
        print("Starting download...")
        dataset_path = processor.download_kaggle_dataset()
        print(f"\n✅ Dataset downloaded successfully!")
        print(f"Location: {dataset_path}")
        
        # Try to find and load the CSV
        csv_file = processor.find_csv_in_directory(dataset_path)
        if csv_file:
            print(f"Found CSV file: {csv_file}")
            
            # Load to show info
            df = processor.load_data(str(csv_file))
            print(f"\nDataset Info:")
            print(f"  Total URLs: {len(df)}")
            print(f"  Benign (0): {len(df[df['label']==0])}")
            print(f"  Malicious (1): {len(df[df['label']==1])}")
        
    except ImportError:
        print("\n❌ Error: kagglehub is not installed")
        print("Install it with: pip install kagglehub")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error downloading dataset: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()

