import csv

city_count = {}
service_count = {}
total_budget = 0

with open("leads.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for lead in reader:

        # Count leads per city
        city = lead["city"]
        if city in city_count:
            city_count[city] += 1
        else:
            city_count[city] = 1

        # Count leads per service
        service = lead["service"]
        if service in service_count:
            service_count[service] += 1
        else:
            service_count[service] = 1

        # Calculate total budget
        total_budget += int(lead["budget"])


print("===== LEAD SUMMARY =====")

print("\nLeads per City:")
for city, count in city_count.items():
    print(city, ":", count)

print("\nLeads per Service:")
for service, count in service_count.items():
    print(service, ":", count)

print("\nTotal Budget: ₹", total_budget)