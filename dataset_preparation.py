import os
import pandas as pd
import requests
from PIL import Image
from io import BytesIO
import random

# Base directory for dataset
base_dir = "waste_dataset"
categories = ["hazardous", "organic", "plastic", "recyclable"]
0
# Create category directories
for category in categories:
    os.makedirs(os.path.join(base_dir, category), exist_ok=True)

# Load image URLs from CSV (assumes first column has URLs)
df = pd.read_csv("all_image_urls.csv")
image_urls = df.iloc[:, 0].dropna().tolist()

# Dummy classifier function (you can replace this with real logic or ML model)
def classify_image(img):
    return random.choice(categories)

# Track how many images we've saved per category
category_counts = {cat: 0 for cat in categories}
max_images_per_category = 50

# Process each image URL
for url in image_urls:
    try:
        # Download the image
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            continue

        # Open the image
        img = Image.open(BytesIO(response.content)).convert("RGB")

        # Classify the image (random for now)
        label = classify_image(img)

        # Save if we haven't reached 50 images for this category
        if category_counts[label] < max_images_per_category:
            count = category_counts[label] + 1
            filename = f"{label}_{count}.jpg"
            save_path = os.path.join(base_dir, label, filename)
            img.save(save_path)
            category_counts[label] += 1

        # Stop if all categories have 50 images
        if all(count >= max_images_per_category for count in category_counts.values()):
            break

    except Exception as e:
        print(f"Error processing {url}: {e}")
        continue

print("✅ Dataset creation complete.")