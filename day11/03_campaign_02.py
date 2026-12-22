class campaign:
    def __init__(self,name,budget,spend,revenue):
        self.name=name
        self.budget=budget
        self.spend=spend
        self.revenue=revenue

    @property
    def budget(self):
        return self.__budget


    @budget.setter
    def budget(self,value):
        if value<0:
            raise ValueError("budget cannot be nagetive")
        self.__budget=value

    def describe(self):
        print("Campaign:", self.name)
        print("Budget:", self.budget)
        print("Spend:", self.spend)
        print("Revenue:", self.revenue)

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

c1 = campaign("SEO Growth", 15000, 10000, 25000)
c2 = campaign("Instagram Growth", 10000, 7000, 18000)
c3 = campaign("Google Ads", 20000, 15000, 30000)

# Create client object
client1 = Client("ABC Company")

# Add campaigns to client
client1.add_campaign(c1)
client1.add_campaign(c2)
client1.add_campaign(c3)

# Display results
print("Client Name:", client1.name)
print("Total Spend:", client1.total_spend())
print("Total Revenue:", client1.total_revenue())
