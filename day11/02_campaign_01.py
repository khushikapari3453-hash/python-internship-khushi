class campaign:
    def __init__(self,name,budget):
        self.name=name
        self.budget=budget

    @property
    def budget(self):
        return self.__budget

    @budget.setter
    def budget(self,value):
        if value<0:
            raise ValueError("budget can not be nagetive")
        self.__budget=value

    def describe(self):
        print(f"campaign name:{self.name}")
        print(f"budget:{self.budget}")

class SEOcampaign(campaign):
    def __init__(self,name,budget,keyword_trecked,avg_position):
        super().__init__(name, budget)
        self.keyword_trecked=keyword_trecked
        self.avg_position=avg_position

    def describe(self):
        print("===== SEO CAMPAIGN =====")
        print("Campaign Name:", self.name)
        print("Budget:", self.budget)
        print("Keywords Tracked:", self.keyword_trecked)
        print("Average Position:", self.avg_position)

class socialcampaign(campaign):
    def __init__(self,name,budget,followers_gained,posts_per_week):
        super().__init__(name,budget)
        self.followers_gained=followers_gained
        self.posts_per_week=posts_per_week

    def describe(self):
        print("===== SOCIAL CAMPAIGN =====")
        print("Campaign Name:", self.name)
        print("Budget:", self.budget)
        print("Followers Gained:", self.followers_gained)
        print("Posts Per Week:", self.posts_per_week)

seo = SEOcampaign("SEO Growth", 15000, 25, 3)

social = socialcampaign("Instagram Growth", 10000, 500, 5)

seo.describe()
social.describe()

seo.budget=20000
print("updated budget:",seo.budget)