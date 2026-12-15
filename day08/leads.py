import csv

# Sample data
cities = ["Rajkot", "Ahmedabad", "Surat", "Vadodara", "Jamnagar"]

services = [
    "SEO",
    "Web Development",
    "Digital Marketing",
    "Social Media",
    "Graphic Design"
]

budgets = [10000, 15000, 20000, 25000, 30000]

# Create 100 dummy leads
with open("leads.csv", "w", newline="", encoding="utf-8") as file:

    fields = ["name", "phone", "city", "service", "budget"]

    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()

    for i in range(1, 101):

        writer.writerow({
            "name": f"Lead {i}",
            "phone": f"900000{i:04d}",
            "city": cities[(i - 1) % len(cities)],
            "service": services[(i - 1) % len(services)],
            "budget": budgets[(i - 1) % len(budgets)]
        })

print("100 leads created successfully!")


# Read leads.csv using DictReader
with open("leads.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    count = 0

    for lead in reader:
        print(lead)
        count += 1

print("Total leads:", count)