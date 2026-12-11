clients = {
    1: {"name": "Rahul", "service": "SEO", "fee": 15000, "city": "Rajkot"},
    2: {"name": "Priya", "service": "Web Design", "fee": 12000, "city": "Ahmedabad"},
    3: {"name": "Amit", "service": "PHP", "fee": 8000, "city": "Rajkot"},
    4: {"name": "Neha", "service": "Digital Marketing", "fee": 18000, "city": "Surat"},
    5: {"name": "Riya", "service": "SEO", "fee": 9000, "city": "Ahmedabad"}
}

print("Clients paying above 10000:")

for client in clients.values():
    if client["fee"] > 10000:
        print(client["name"], client["fee"])

city_group = {}

for client in clients.values():
    city = client["city"]
    name = client["name"]

    if city not in city_group:
        city_group[city] = []

    city_group[city].append(name)

print("\nClients Grouped by City:")

for city, names in city_group.items():
    print(city, ":", names)
    