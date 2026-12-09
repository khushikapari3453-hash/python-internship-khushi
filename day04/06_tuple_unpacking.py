clients = [
    ("Rahul", "Rajkot", 5000),
    ("Amit", "Ahmedabad", 7000),
    ("Priya", "Surat", 6000),
    ("Neha", "Vadodara", 8000),
    ("Jay", "Mumbai", 4000)
]
total=0

for name,city,monthly_fee in clients:
    print(f"NAME:{name}")
    print(f"CITY:{city}")
    print(f"MONTHLY_FEE:{monthly_fee}")
    print("-----------------------")

    total=total+monthly_fee

print(f"total monthly revanew:{total}")