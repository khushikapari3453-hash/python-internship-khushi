text=input("enter word:")
count=0
vowels=""

for char in text:
    if char.lower() in "aeiou":
        count=count+1
        vowels=vowels+char+" "

print(f"vowels count:{count}")
print(f"vowels:{vowels}")
