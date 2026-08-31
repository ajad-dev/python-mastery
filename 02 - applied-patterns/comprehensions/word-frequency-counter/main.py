text_block = (
    "The quick brown fox jumps over the lazy dog. The dog barks, and the fox runs away!"
)

def tokenize_text(text: str) -> list[str]:
    return [
        word.lower().replace(".", "").replace(",", "").replace("!", "")
        for word in text.split()
    ]

def count_frequencies(words: list[str]) -> dict[str, int]:
    return {word : words.count(word) for word in set(words)}

def filter_common_words(frequencies: dict[str, int], threshold: int) -> dict[str, int]:
    return {word : count for word, count in frequencies.items() if count >= threshold}
