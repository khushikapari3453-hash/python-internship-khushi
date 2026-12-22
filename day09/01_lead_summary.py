import csv

try:
    with open("leads.csv", "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        required_columns = ["name", "phone", "city", "service", "budget"]

        # Check empty file
        if not reader.fieldnames:
            print("Sorry! CSV file is empty.")

        # Check column names
        elif not all(col in reader.fieldnames for col in required_columns):
            print("Invalid CSV! Required columns are missing.")

        else:
            total_budget = 0
            valid_leads = 0

            for lead in reader:

                # Check budget
                try:
                    budget = float(lead["budget"])

                except (ValueError, TypeError):
                    print("Invalid budget for:", lead["name"])
                    continue

                total_budget += budget
                valid_leads += 1

            if valid_leads == 0:
                print("No valid leads found.")

            else:
                print("Total valid leads:", valid_leads)
                print("Total budget: ₹", total_budget)

except FileNotFoundError:
    print("Sorry! leads.csv file not found.")

except PermissionError:
    print("Permission denied! Please check the file.")

except OSError:
    print("Unable to read the CSV file.")