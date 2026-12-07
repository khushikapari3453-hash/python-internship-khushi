text=input("enter any text:")
words=text.split()

print("email address:")

for word in words:
    if "@" in word:
        print(word)