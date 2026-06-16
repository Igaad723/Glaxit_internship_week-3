import re


# Function to remove URLs from text
def remove_links(text):
    text = str(text)
    return re.sub(r'http\S+|www\S+', '', text)


# Function to remove HTML tags
def remove_html(text):
    text = str(text)
    return re.sub(r'<.*?>', '', text)


# Function to remove emojis and special characters
def remove_emojis(text):
    text = str(text)
    return re.sub(r'[^\w\s]', '', text)


# Function to convert text to lowercase
def normalize_text(text):
    text = str(text)
    return text.lower()


# Function to remove very short sentences
def remove_short(text):
    text = str(text)
    words = text.split()
    return text if len(words) > 3 else None