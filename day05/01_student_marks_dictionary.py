marks = {
    "Rahul": 85,
    "Priya": 95,
    "Amit": 70,
    "Neha": 90
}

total = sum(marks.values())
average = total / len(marks)

topper = max(marks, key=marks.get)

print("Average Marks:", average)
print("Topper:", topper)
print("Topper Marks:", marks[topper])