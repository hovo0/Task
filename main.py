import re

def build_subword_vocab(text, min_freq):
    """
    Build a vocabulary of subwords from training text.
    Args:
        text (str): Training text from which to build the vocabulary.
        min_freq (int): Minimum number of occurrences for a subword to be included.

    Returns:
        set: A set of subwords meeting the frequency requirement.
    """
    text = re.sub(r'[^a-z\s]', ' ', text.lower())
    words = text.split()
    freq = {}
    for word in words:
        for i in range(len(word)):
            for j in range(i+1, len(word)+1):
                sub = word[i:j]
                freq[sub] = freq.get(sub, 0) + 1
    vocab = set()
    for sub, count in freq.items():
        if count >= min_freq:
            vocab.add(sub)
    return vocab


def tokenize_with_vocab(text, vocab):
    """
    Tokenize input text using a subword vocabulary with a greedy longest-match-first strategy.
    Args:
        text (str): Input sentence to tokenize.
        vocab (set): Subword vocabulary created by build_subword_vocab().

    Returns:
        list: List of tokens (subwords or single characters).
    """
    text = re.sub(r'[^a-z\s]', ' ', text.lower()).strip()
    tokens = []
    i = 0
    while i < len(text):
        if text[i] == " ":
            i += 1
            continue
        longest = ""
        for sub in vocab:
            if text.startswith(sub, i) and len(sub) > len(longest):
                longest = sub
        if longest:
            tokens.append(longest)
            i += len(longest)
        else:
            tokens.append(text[i])
            i += 1
    return tokens


training_text = "International, interaction! Interstellar: Internal? Intentional."
vocab = build_subword_vocab(training_text, 2)
print(tokenize_with_vocab("Intentional", vocab))