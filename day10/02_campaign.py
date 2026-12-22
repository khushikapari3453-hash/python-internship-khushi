#Create class Campaign with name, platform, budget, spend, revenue. Methods:
#remaining_budget(), roi(), is_over_budget().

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

c1=campaign("summer sale","instagram",10000,9000,15000)

print(f"campsign name:{c1.name}")
print(f"platform:{c1.platform}")
print(f"budget:{c1.budget}")
print(f"spend:{c1.spend}")
print(f"revenue:{c1.revenue}")

print(f"remaining budget:{c1.remaining_budget()}")
print(f"ROI:{c1.roi()}")
print(f"over budget:{c1.is_over_budget()}")
