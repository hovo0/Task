# Subword Vocabulary Builder and Tokenizer

This project provides two Python functions for building a subword vocabulary 
from training text and tokenizing new sentences using a greedy longest-match-first strategy.

## Functions

### `build_subword_vocab(text: str, min_freq: int) -> set`
Builds a vocabulary of subwords based on the training text.

**Parameters**:
- `text`: The training text from which to extract subwords.
- `min_freq`: Minimum frequency for a subword to be included in the vocabulary.

**Returns**:
- `set`: A set of subwords meeting the frequency requirement.

---

### `tokenize_with_vocab(text: str, vocab: set) -> list`
Tokenizes an input sentence using a greedy longest-match-first approach.

**Parameters**:
- `text`: The input sentence to tokenize.
- `vocab`: The subword vocabulary created by `build_subword_vocab()`.

**Returns**:
- `list`: List of tokens (subwords or single characters).

---

## Example

```python
from subword_tokenizer import build_subword_vocab, tokenize_with_vocab

training_text = "International, interaction! Interstellar: Internal? Intentional."
vocab = build_subword_vocab(training_text, min_freq=2)

sentence = "Intentional"
tokens = tokenize_with_vocab(sentence, vocab)

print(tokens)  # ['inte', 'nt', 'ional']
