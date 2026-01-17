import requests
import os

url = "https://github.com/serengil/deepface_models/releases/download/v1.0/facenet_weights.h5"
home = os.path.expanduser("~")
target_dir = os.path.join(home, ".deepface", "weights")
target_file = os.path.join(target_dir, "facenet_weights.h5")

print(f"Downloading facenet_weights.h5...")
print(f"URL: {url}")
print(f"Target: {target_file}")

# Ensure directory exists
os.makedirs(target_dir, exist_ok=True)

# Download the file
response = requests.get(url, stream=True)
total_size = int(response.headers.get('content-length', 0))

print(f"File size: {total_size / (1024*1024):.2f} MB")

with open(target_file, 'wb') as f:
    downloaded = 0
    for chunk in response.iter_content(chunk_size=8192):
        if chunk:
            f.write(chunk)
            downloaded += len(chunk)
            percent = (downloaded / total_size) * 100 if total_size > 0 else 0
            print(f"\rProgress: {percent:.1f}%", end='')

print(f"\n\nDownload complete!")
print(f"File saved to: {target_file}")

# Verify file size
actual_size = os.path.getsize(target_file) / (1024 * 1024)
print(f"Actual file size: {actual_size:.2f} MB")

if actual_size > 80:  # facenet_weights should be around 90MB
    print("\nModel downloaded successfully!")
else:
    print("\nWarning: File size seems incorrect")
