import os
import urllib.request

def download_dataset():
    url = "https://raw.githubusercontent.com/azar-s91/dataset/master/BankChurners.csv"
    dest_dir = os.path.join("data", "raw")
    dest_path = os.path.join(dest_dir, "BankChurners.csv")
    
    print(f"Ensuring destination directory exists: {dest_dir}")
    os.makedirs(dest_dir, exist_ok=True)
    
    print(f"Downloading dataset from {url} to {dest_path}...")
    try:
        urllib.request.urlretrieve(url, dest_path)
        print("Download completed successfully!")
        
        # Verify file size
        file_size = os.path.getsize(dest_path)
        print(f"Downloaded file size: {file_size / (1024 * 1024):.2f} MB")
    except Exception as e:
        print(f"Error occurred during download: {e}")
        raise e

if __name__ == "__main__":
    download_dataset()
