#Let's create a Campaign class with __init__(, three methods and __str__( to display a formatted summary of each campaign.

class campaign:
    def __init__(self,name,platform,budget,spend,revenue):
        self.name=name
        self.platform=platform
        self.budget=budget
        self.spend=spend
        self.revenue=revenue

    def remaining_budget(self):
        return self.budget-self.spend

    def roi(self):
        if self.spend==0:
            return 0
        return ((self.revenue-self.spend)/self.spend)*100

    def is_over_budget(self):
        return self.spend>self.budget

    def __str__(self):
        return(
            f"campsign name:{self.name}"
            f"platform:{self.platform}\n"
            f"budget:{self.budget}\n"
            f"spend:{self.spend}\n"
            f"revenue:{self.revenue}"
            f"remaining budget:{self.remaining_budget()}\n"
            f"ROI:{self.roi():.2f}%\n"
            f"over budget:{self.is_over_budget()}\n"
        )     

c1 = campaign("Summer Sale", "Instagram", 10000, 8000, 20000)

c2 = campaign("Diwali Sale", "Google Ads", 15000, 18000, 30000)

c3 = campaign("Winter Sale", "Facebook", 20000, 12000, 18000)

print("===== CAMPAIGN SUMMARY =====")

print(c1)
print(c2)
print(c3)
