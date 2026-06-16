import pandas as pd
from utilities import remove_emojis

# Step 1: Read the scraped dataset
data = pd.read_csv("data/crawled_posts.csv")

# Step 2: Clean the 'Text' column by removing emojis
data["Text"] = data["Text"].apply(lambda text: remove_emojis(str(text)))

# Step 3: Save the cleaned dataset
data.to_csv("data/clean_posts.csv", index=False)

print("Cleaned file created successfully!")