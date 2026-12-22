import json

# 1. Create 5 clients with nested services list
clients = [
    {
        "name": "Rahul",
        "city": "Rajkot",
        "services": ["SEO", "Web Development"]
    },
    {
        "name": "Priya",
        "city": "Surat",
        "services": ["Social Media", "Graphic Design"]
    },
    {
        "name": "Amit",
        "city": "Ahmedabad",
        "services": ["SEO", "Digital Marketing"]
    },
    {
        "name": "Neha",
        "city": "Vadodara",
        "services": ["Web Development", "SEO"]
    },
    {
        "name": "Ravi",
        "city": "Jamnagar",
        "services": ["Graphic Design", "Social Media"]
    }
]

# 2. Save clients to JSON file
with open("clients.json", "w", encoding="utf-8") as file:
    json.dump(clients, file, indent=4)

print("5 clients saved successfully!")

# 3. Load clients from JSON file
with open("clients.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print("\nExisting Clients:")
for client in data:
    print(client["name"], "-", client["city"], "-", client["services"])

# 4. Add a new client
new_client = {
    "name": "Jay",
    "city": "Rajkot",
    "services": ["SEO", "Social Media"]
}

data.append(new_client)

# 5. Save updated clients again
with open("clients.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

print("\nNew client added successfully!")
print("Total clients:", len(data))