import csv

# Read leads.csv
with open("leads.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    hot_leads = []

    for lead in reader:

        if lead["city"] == "Rajkot" and int(lead["budget"]) > 20000:

            hot_leads.append(lead)


# Write filtered leads into a new CSV file
with open("hot_leads.csv", "w", newline="", encoding="utf-8") as file:

    fields = ["name", "phone", "city", "service", "budget"]

    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()

    writer.writerows(hot_leads)


print("Hot leads saved successfully!")
print("Total hot leads:", len(hot_leads))