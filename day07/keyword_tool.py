
from utils import clean_keywords, word_count

keywords = []

while True:

    print("\n===== COMMAND-LINE KEYWORD TOOL =====")
    print("1. Enter Keywords")
    print("2. Clean and Dedupe")
    print("3. Show Word Count and Long-tail Keywords")
    print("4. Find Top Words")
    print("5. Save to keywords.txt")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    # Validation: Empty menu choice
    if choice == "":
        print("Error: Please enter a menu choice.")
        continue

    # Validation: Wrong menu choice
    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Invalid choice! Please enter a number from 1 to 6.")
        continue

    if choice == "1":

        user_input = input("Enter keywords separated by commas: ").strip()

        # Validation: Empty keyword input
        if user_input == "":
            print("Error: Keywords cannot be empty.")
            continue

        new_keywords = user_input.split(",")

        for word in new_keywords:
            if word.strip() != "":
                keywords.append(word.strip())

        print("Keywords added successfully!")

    elif choice == "2":

        if not keywords:
            print("Please enter keywords first.")
        else:
            keywords = clean_keywords(keywords)
            print("Cleaned Keywords:", keywords)

    elif choice == "3":

        if not keywords:
            print("Please enter keywords first.")
        else:
            total_words = word_count(" ".join(keywords))
            print("Total Word Count:", total_words)

            print("\nLong-tail Keywords:")

            found = False

            for word in keywords:
                if len(word.split()) > 3:
                    print(word)
                    found = True

            if not found:
                print("No long-tail keywords found.")

    elif choice == "4":

        if not keywords:
            print("Please enter keywords first.")
        else:
            word_frequency = {}

            for keyword in keywords:
                for word in keyword.split():

                    word = word.lower()

                    if word in word_frequency:
                        word_frequency[word] += 1
                    else:
                        word_frequency[word] = 1

            top_words = sorted(
                word_frequency.items(),
                key=lambda x: x[1],
                reverse=True
            )

            print("\nTop 5 Words:")

            for word, count in top_words[:5]:
                print(word, ":", count)

    elif choice == "5":

        if not keywords:
            print("No keywords to save.")
        else:
            try:
                with open("keywords.txt", "w") as file:
                    for keyword in keywords:
                        file.write(keyword.strip() + "\n")

                print("Keywords saved successfully!")

            except OSError:
                print("Error: Unable to save the file.")

    elif choice == "6":

        print("Thank you for using Keyword Tool!")
        break
