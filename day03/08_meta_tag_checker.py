title=input("enter any title:")
description=input("enter any description:")

title_count=len(title)
description_count=len(description)

print(f"title length are:{title_count}")

if title_count>60:
    print("title length:to long")
elif title_count<30:
    print("title length:to short")
else:
    print("title length is good")

print(f"description length are:{description_count}")

if description_count>160:
    print("description length:to long")
elif description_count<70:
    print("description length:to short")
else:
    print("description length is good")

