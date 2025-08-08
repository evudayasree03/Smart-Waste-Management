import pandas as pd
import os
import requests
from tqdm import tqdm

df = pd.read_csv("", header=None, names=['url'])
df = df.dropna().reset_index(drop=True)
#Drop empty boxes and reset the index

categories = {
    'plastic': (0,49),
    'organic': (50,99),
    'recyclable': (100, 149),
    'hazardous': (150,199)
}

base_dir = "waste_dataset"
os.makedirs(base_dir, exist_ok=True)

#Iterate and download images by assigned category
for category, (start, end) in categories.items():
    category_dir = os.path.join(base_dir, category)
    os.makedirs(category_dir, exist_ok=True)

    for i in range(start, min(end +1, len(df))):
        #Avoid error
        try:
            url = df.loc[i, "url"]
            filename = f"{category}_{i}.jpg"
            save_path = os.path.join(category_dir, filename)

            r = requests.get(url, timeout=5)
            if r.status_code == 200:
                with open(save_path, 'wb') as f:
                    f.write(r.content)
            else:
                print(f" Skipped: {url} - Status {r.status_code}")
        
        except Exception as e:
            print(f"Error with index {i} : {e}")