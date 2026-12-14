import re


def get_words(text):
    return re.findall(r"\b[\w'’-]+\b", text.lower())


def count_specific_word(text, search_word):
    words = get_words(text)
    count = 0
    index = 0

    while index < len(words):
        if words[index] == search_word.lower():
            count += 1
        index += 1

    return count


def identify_most_common_word(text):
    counts = {}

    for word in get_words(text):
        counts[word] = counts.get(word, 0) + 1

    if not counts:
        return None

    return max(counts, key=counts.get)


def calculate_average_word_length(text):
    words = get_words(text)

    if words:
        return sum(len(word) for word in words) / len(words)
    else:
        return 0.0


def count_paragraphs(text):
    paragraphs = re.split(r"\n\s*\n", text.strip())
    return len([p for p in paragraphs if p.strip()])


def count_sentences(text):
    sentences = re.split(r"[.!?]+[\"'”’)]*(?:\s+|$)", text.strip())
    return len([s for s in sentences if s.strip()])


if __name__ == "__main__":
    with open("news_article.txt", "r", encoding="utf-8") as file:
        article = file.read()

    print("Count of 'the':", count_specific_word(article, "the"))
    print("Most common word:", identify_most_common_word(article))
    print("Average word length:", round(calculate_average_word_length(article), 2))
    print("Paragraphs:", count_paragraphs(article))
    print("Sentences:", count_sentences(article))