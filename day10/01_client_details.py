class client:
    def __init__(self,name,city,monthly_fee):
        self.name=name
        self.city=city
        self.monthly_fee=monthly_fee

    def annual_value(self):
        return self.monthly_fee*12

    def details(self):
        print(f"Name:{self.name}")
        print(f"City:{self.city}")
        print(f"Monthly Fee:{self.monthly_fee}")
        print(f"Annual Value:{self.annual_value()}")

c1=client("khushi","rajkot",50000)
c1.details()