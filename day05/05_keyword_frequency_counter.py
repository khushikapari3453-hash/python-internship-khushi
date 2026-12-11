text = input("Enter blog paragraph: ")

common_words = ["the", "is", "a", "and", "to", "of", "in"]

words = text.lower().split()

word_count = {}

for word in words:
    word = word.strip(".,!?;:")

    if word not in common_words and word != "":
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)

print("Top 10 Keywords:")

for word, count in sorted_words[:10]:
    print(word, ":", count)