# Day 11 – Object-Oriented Programming (OOP)

## 1. Topics Covered

- Inheritance
- Single Inheritance
- Multilevel Inheritance
- `super()` function
- Method Overriding
- Encapsulation
- Public, Protected and Private Members
- Getters and Setters
- `@property` Decorator
- Polymorphism
- Composition
- Difference between Inheritance and Composition

---

## 2. Inheritance

Inheritance is an OOP concept in which one class can use the properties and methods of another class.

- Parent Class: The class whose properties are inherited.
- Child Class: The class that inherits properties from the parent class.

### Example

```python
class Campaign:
    def __init__(self, name, budget):
        self.name = name
        self.budget = budget

    def describe(self):
        print("Campaign:", self.name)
        print("Budget:", self.budget)


class SEOcampaign(Campaign):
    def show_keyword(self):
        print("SEO Campaign")


c1 = SEOcampaign("Google SEO", 50000)

c1.describe()
c1.show_keyword()
```

### Output

```text
Campaign: Google SEO
Budget: 50000
SEO Campaign
```

## 3. Types of Inheritance

### Single Inheritance

One child class inherits from one parent class.

```python
class Campaign:
    def show(self):
        print("Campaign")


class SEOcampaign(Campaign):
    pass
```

### Multilevel Inheritance

A class inherits from a child class, forming multiple levels.

```python
class Campaign:
    def show_campaign(self):
        print("Campaign")


class SEOcampaign(Campaign):
    def show_seo(self):
        print("SEO Campaign")


class LocalSEO(SEOcampaign):
    def show_local(self):
        print("Local SEO")
```

---

## 4. super() Function

`super()` is used to call parent class methods or constructors from a child class.

### Example

```python
class Campaign:
    def __init__(self, name, budget):
        self.name = name
        self.budget = budget


class SEOcampaign(Campaign):
    def __init__(self, name, budget, keyword_tracked):
        super().__init__(name, budget)
        self.keyword_tracked = keyword_tracked


c1 = SEOcampaign("SEO", 50000, 20)

print(c1.name)
print(c1.budget)
print(c1.keyword_tracked)
```

### Output

```text
SEO
50000
20
```

---

## 5. Method Overriding

Method overriding happens when a child class defines a method with the same name as a method in its parent class.

### Example

```python
class Campaign:
    def show(self):
        print("General Campaign")


class SEOcampaign(Campaign):
    def show(self):
        print("SEO Campaign")


c1 = SEOcampaign()
c1.show()
```

### Output

```text
SEO Campaign
```

The child class method overrides the parent class method.

---

## 6. Encapsulation

Encapsulation means combining data and methods inside a class and controlling access to the data.

Python has three common naming conventions:

### Public Members

Public members can be accessed from anywhere.

```python
class Campaign:
    def __init__(self):
        self.name = "SEO"

c1 = Campaign()
print(c1.name)
```

### Protected Members

Protected members use a single underscore `_`. They are intended for use inside the class and its subclasses.

```python
class Campaign:
    def __init__(self):
        self._budget = 50000
```

### Private Members

Private members use double underscores `__`. Python applies name mangling to these attributes.

```python
class Campaign:
    def __init__(self):
        self.__budget = 50000

    def show_budget(self):
        print(self.__budget)


c1 = Campaign()
c1.show_budget()
```

---

## 7. Getters and Setters

Getters are used to read data, and setters are used to update data with validation.

### Example

```python
class Campaign:
    def __init__(self, budget):
        self._budget = budget

    def get_budget(self):
        return self._budget

    def set_budget(self, budget):
        if budget > 0:
            self._budget = budget
        else:
            print("Invalid Budget")


c1 = Campaign(50000)

print(c1.get_budget())

c1.set_budget(60000)

print(c1.get_budget())
```

### Output

```text
50000
60000
```

---

## 8. @property Decorator

The `@property` decorator allows us to access a method like an attribute.

It is useful for controlling and validating data.

### Example

```python
class Campaign:
    def __init__(self, budget):
        self._budget = budget

    @property
    def budget(self):
        return self._budget

    @budget.setter
    def budget(self, value):
        if value > 0:
            self._budget = value
        else:
            print("Invalid Budget")


c1 = Campaign(50000)

print(c1.budget)

c1.budget = 60000

print(c1.budget)
```

### Output

```text
50000
60000
```

---

## 9. Polymorphism

Polymorphism means one method or interface can have different behaviors depending on the object.

### Example

```python
class SEOcampaign:
    def execute(self):
        print("Running SEO Campaign")


class SocialCampaign:
    def execute(self):
        print("Running Social Media Campaign")


campaigns = [SEOcampaign(), SocialCampaign()]

for campaign in campaigns:
    campaign.execute()
```

### Output

```text
Running SEO Campaign
Running Social Media Campaign
```

---

## 10. Composition

Composition is an OOP concept where one class contains an object of another class.

It represents a "has-a" relationship.

### Example

```python
class Campaign:
    def __init__(self, name):
        self.name = name

    def show_campaign(self):
        print("Campaign:", self.name)


class Client:
    def __init__(self, name, campaign):
        self.name = name
        self.campaign = campaign

    def show_client(self):
        print("Client:", self.name)
        self.campaign.show_campaign()


c1 = Campaign("SEO Campaign")

client1 = Client("Rahul", c1)

client1.show_client()
```

### Output

```text
Client: Rahul
Campaign: SEO Campaign
```

Here, a Client has a Campaign object. This is called Composition.

---

## 11. Difference Between Inheritance and Composition

| Inheritance | Composition |
|---|---|
| Represents an is-a relationship. | Represents a has-a relationship. |
| Child class inherits from parent class. | One class contains another class object. |
| Example: SEOcampaign is a Campaign. | Example: Client has a Campaign. |

---

## 12. Important Questions and Answers

### Q1. What does super() do?

**Answer:** `super()` is used to call the parent class methods or constructor from a child class. It helps reuse parent class code.

### Q2. What is method overriding?

**Answer:** Method overriding happens when a child class defines a method with the same name as a method in its parent class. The child class provides its own implementation.

### Q3. Why use @property?

**Answer:** `@property` is used to access a method like an attribute. It helps control and validate data without directly accessing the variable.

### Q4. What is composition?

**Answer:** Composition is an OOP concept where one class contains an object of another class. It represents a has-a relationship.
