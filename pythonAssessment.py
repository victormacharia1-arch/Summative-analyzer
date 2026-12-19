import re


def get_words(text):
    """Return a list of lowercase words, ignoring punctuation."""
    return re.findall(r"[a-z0-9]+(?:'[a-z0-9]+)*", text.lower())


def count_specific_word(text, word):
    """Count how many times `word` appears in `text` (whole words, case-insensitive)."""
    target = word.lower().strip()
    count = 0
    for current in get_words(text):
        if current == target:
            count += 1
    return count


def identify_most_common_word(text):
    """Return the most common word, or None for an empty string."""
    words = get_words(text)
    if not words:
        return None
    frequencies = {}
    for word in words:
        frequencies[word] = frequencies.get(word, 0) + 1
    return max(frequencies, key=frequencies.get)


def calculate_average_word_length(text):
    """Return the average word length as a float (0 for an empty string)."""
    words = get_words(text)
    if not words:
        return 0
    return sum(len(word) for word in words) / len(words)


def count_paragraphs(text):
    """Count blocks of text separated by empty lines (empty string returns 1)."""
    lines = text.splitlines()
    count = 0
    in_paragraph = False
    index = 0
    while index < len(lines):
        if lines[index].strip():
            if not in_paragraph:
                count += 1
                in_paragraph = True
        else:
            in_paragraph = False
        index += 1
    return count if count > 0 else 1


def count_sentences(text):
    """Count sentences ending in . ! or ? (empty string returns 0)."""
    parts = re.split(r"[.!?]+", text)
    count = len([part for part in parts if part.strip()])
    return count if count > 0 else 1


def read_article(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def main():
    article = read_article("news_article.txt")
    search_word = "the"
    print(f"Count of '{search_word}': {count_specific_word(article, search_word)}")
    print(f"Most common word: {identify_most_common_word(article)}")
    print(f"Average word length: {calculate_average_word_length(article):.2f}")
    print(f"Number of paragraphs: {count_paragraphs(article)}")
    print(f"Number of sentences: {count_sentences(article)}")


if __name__ == "__main__":
    main()