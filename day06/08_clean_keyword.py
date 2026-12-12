def cleaned_keyword(words):
    cleaned=[]

    for word in words:
        word=word.strip().lower()

        if word not in cleaned:
            cleaned.append(word)

    cleaned.sort()
    return cleaned

keywords = [" Python ", "SEO", "python", " HTML ", "seo"]
print(cleaned_keyword(keywords))