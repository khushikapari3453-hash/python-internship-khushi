import datetime

campaigns = []

# Input campaign details
total = int(input("How many campaigns? "))

for i in range(total):
    print("\nEnter Campaign", i + 1)

    name = input("Campaign name: ")
    end_date = input("End date (YYYY-MM-DD): ")

    try:
        deadline = datetime.datetime.strptime(
            end_date, "%Y-%m-%d"
        ).date()

        campaigns.append({
            "name": name,
            "end_date": deadline
        })

    except ValueError:
        print("Invalid date! Please use YYYY-MM-DD format.")

# Check deadlines
today = datetime.date.today()

print("\n===== CAMPAIGN DEADLINE TRACKER =====")
print("Today's Date:", today)

for campaign in campaigns:

    days_left = (campaign["end_date"] - today).days

    print("\nCampaign:", campaign["name"])
    print("End Date:", campaign["end_date"])

    if days_left < 0:
        print("Status: OVERDUE")
        print("Overdue by:", abs(days_left), "days")

    elif days_left == 0:
        print("Status: Deadline is TODAY!")

    else:
        print("Days Left:", days_left)
        print("Status: ON TRACK")