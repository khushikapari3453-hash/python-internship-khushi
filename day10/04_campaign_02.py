#Let's use a list of Campaign objects and find the campaign with the highest ROI using Python's max() function.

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
            f"campaign name:{self.name}\n"
            f"platform:{self.platform}\n"
            f"ROI:{self.roi():.2f}%\n"
        )
campaign=[
    campaign("Summer Sale", "Instagram", 10000, 8000, 20000),
    campaign("Diwali Sale", "Google Ads", 15000, 18000, 30000),
    campaign("Winter Sale", "Facebook", 20000, 12000, 18000)
]

# Find campaign with best ROI

best_campaign=max(campaign, key=lambda c:c.roi())
print(best_campaign)