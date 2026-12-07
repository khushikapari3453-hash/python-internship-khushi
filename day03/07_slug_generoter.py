title=input("enter any santance:")

slug=title.lower()
slug=slug.replace(" ","-")

result=""

for char in slug:
    if char.isalnum() or char=="-":
        result=result+char

print(f"new slug is:{result}")
