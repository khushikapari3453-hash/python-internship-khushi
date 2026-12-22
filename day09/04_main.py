from campaign_utils import calculate_days_left, campaign_status

print("===== CAMPAIGN DEADLINE TRACKER =====")

campaigns = [
    {"name": "SEO Campaign", "end_date": "2027-01-10"},
    {"name": "Summer Sale", "end_date": "2026-12-20"},
    {"name": "Social Media", "end_date": "2026-12-22"}
]

for campaign in campaigns:

    days_left = calculate_days_left(campaign["end_date"])

    status = campaign_status(days_left)

    print("\nCampaign:", campaign["name"])
    print("End Date:", campaign["end_date"])

    if days_left < 0:
        print("Overdue by:", abs(days_left), "days")

    elif days_left == 0:
        print("Deadline is today!")

    else:
        print("Days left:", days_left)

    print("Status:", status)