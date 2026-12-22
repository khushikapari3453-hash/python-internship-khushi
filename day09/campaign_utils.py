import datetime

def calculate_days_left(end_date):
    deadline = datetime.datetime.strptime(
        end_date, "%Y-%m-%d"
    ).date()

    today = datetime.date.today()

    return (deadline - today).days


def campaign_status(days_left):

    if days_left < 0:
        return "OVERDUE"

    elif days_left == 0:
        return "DEADLINE TODAY"

    else:
        return "ON TRACK"


# Run only when this file is executed directly
if __name__ == "__main__":
    print("Campaign Utility Module")
    print(calculate_days_left("2027-01-10"))