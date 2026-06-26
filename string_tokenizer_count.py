#!/usr/bin/env python3
"""Word tokenizer and counter."""

import re
from collections import Counter


def tokenizer_counter(text):
    """Tokenize string, remove punctuation, lowercase, count words, return sorted dict.

    Args:
        text: A string to tokenize and count.

    Returns:
        A dictionary with words as keys and their counts as values,
        sorted alphabetically by word.
    """
    # Remove non-alphanumeric characters (keep letters, digits, spaces)
    clean = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    # Convert to lowercase and split into words
    words = clean.lower().split()
    # Count words and sort alphabetically by key
    return dict(sorted(Counter(words).items()))
