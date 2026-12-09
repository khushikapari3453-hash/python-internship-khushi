num=[10,20,40,10,30,50,10,60]

result=[]

for n in num:
    if n not in result:
        result.append(n)

print(f"original list:{num}")
print(f"result:{result}")

