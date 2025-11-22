def count_specific_word(text, search_word):
    words = text.lower().split()
    search_word = search_word.lower()
    count = 0

    for word in words:
        word = word.replace(".", "")
        word = word.replace(",", "")
        word = word.replace("!", "")
        word = word.replace("?", "")
        word = word.replace(";", "")
        word = word.replace(":", "")

        if word == search_word:
            count = count + 1

    return count


def identify_most_common_word(text):
    words = text.lower().split()

    clean_words = []
    for word in words:
        word = word.replace(".", "")
        word = word.replace(",", "")
        word = word.replace("!", "")
        word = word.replace("?", "")
        word = word.replace(";", "")
        word = word.replace(":", "")
        if word != "":
            clean_words.append(word)

    most_common_word = ""
    highest_count = 0

    for word in clean_words:
        count = 0
        for other_word in clean_words:
            if word == other_word:
                count = count + 1

        if count > highest_count:
            highest_count = count
            most_common_word = word

    return most_common_word


def calculate_average_word_length(text):
    words = text.split()
    total_length = 0
    number_of_words = 0

    for word in words:
        word = word.replace(".", "")
        word = word.replace(",", "")
        word = word.replace("!", "")
        word = word.replace("?", "")
        word = word.replace(";", "")
        word = word.replace(":", "")

        if word != "":
            total_length = total_length + len(word)
            number_of_words = number_of_words + 1

    average = total_length / number_of_words
    return average


def count_paragraphs(text):
    paragraphs = text.split('\n\n')
    count = 0

    for para in paragraphs:
        if para != "" and para != "\n":
            count = count + 1

    if count == 0:
        count = 1

    return count


def count_sentences(text):
    count = 0

    for letter in text:
        if letter == "." or letter == "!" or letter == "?":
            count = count + 1

    if count == 0:
        count = 1

    return count


print("=" * 60)
print("News Article Text Analysis Program")
print("=" * 60)

file_path = input("\nEnter the path to the news article file: ")

file = open(file_path, 'r')
article_text = file.read()
file.close()

print("\nText successfully loaded!")
print("-" * 60)

search_word = input("\nEnter a word to count: ")
word_count = count_specific_word(article_text, search_word)
print(f"The word '{search_word}' appears {word_count} times in the text.")

most_common = identify_most_common_word(article_text)
print(f"\nThe most common word is: '{most_common}'")

avg_length = calculate_average_word_length(article_text)
print(f"\nThe average word length is: {avg_length:.2f} characters")

paragraph_count = count_paragraphs(article_text)
print(f"\nThe text contains {paragraph_count} paragraph(s).")

sentence_count = count_sentences(article_text)
print(f"\nThe text contains {sentence_count} sentence(s).")

print("\n" + "=" * 60)
print("Analysis complete!")
print("=" * 60)
