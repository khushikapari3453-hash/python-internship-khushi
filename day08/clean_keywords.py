from utils import clean_keywords

# Read keywords from file
with open("keywords.txt", "r", encoding="utf-8") as file:
    keywords = file.readlines()

# Clean keywords using utils.py
cleaned = clean_keywords(keywords)

# Write cleaned keywords into a new file
with open("cleaned_keywords.txt", "w", encoding="utf-8") as file:
    for word in cleaned:
        file.write(word + "\n")

print("Keywords cleaned successfully!")
print("Total original keywords:", len(keywords))
print("Total cleaned keywords:", len(cleaned))
print("Duplicates removed:", len(keywords) - len(cleaned))