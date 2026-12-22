
class Campaign:
    def __init__(self, name, budget, spend, revenue):
        self.name = name
        self.budget = budget
        self.spend = spend
        self.revenue = revenue

    @property
    def budget(self):
        return self.__budget

    @budget.setter
    def budget(self, value):
        if value < 0:
            raise ValueError("Budget cannot be negative")
        self.__budget = value


class Client:
    def __init__(self, name):
        self.name = name
        self.campaigns = []

    def add_campaign(self, campaign_obj):
        self.campaigns.append(campaign_obj)

    def total_spend(self):
        total = 0
        for c in self.campaigns:
            total += c.spend
        return total

    def total_revenue(self):
        total = 0
        for c in self.campaigns:
            total += c.revenue
        return total


# Create Client 1
client1 = Client("ABC Company")
client1.add_campaign(Campaign("SEO Growth", 15000, 10000, 25000))
client1.add_campaign(Campaign("Google Ads", 20000, 15000, 30000))

# Create Client 2
client2 = Client("XYZ Company")
client2.add_campaign(Campaign("Instagram Growth", 10000, 7000, 18000))
client2.add_campaign(Campaign("Facebook Ads", 12000, 8000, 20000))

# Create Client 3
client3 = Client("PQR Company")
client3.add_campaign(Campaign("Content Marketing", 8000, 5000, 14000))
client3.add_campaign(Campaign("Email Marketing", 6000, 4000, 10000))


# Store all clients in a list
clients = [client1, client2, client3]


# Print full summary table
print("=" * 85)
print("                         CLIENT CAMPAIGN SUMMARY")
print("=" * 85)

print(f"{'Client':<18} {'Campaign':<20} {'Budget':>10} {'Spend':>10} {'Revenue':>12}")
print("-" * 85)

for client in clients:
    for c in client.campaigns:
        print(f"{client.name:<18} {c.name:<20} {c.budget:>10} {c.spend:>10} {c.revenue:>12}")

    print("-" * 85)
    print(f"{'TOTAL - ' + client.name:<38} {client.total_spend():>10} {client.total_revenue():>12}")
    print("-" * 85)
