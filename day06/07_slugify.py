def slugify(text):
    text= text.lower()
    text= text.strip()
    text= text.replace(" ","-")
    return text

text=input("enter text:")
print("slugify text:",slugify(text))