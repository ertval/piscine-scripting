#!/usr/bin/env python3
"""String processing utilities."""

import re


def tokenize(sentence):
    """Tokenize a sentence into lowercase words.

    Removes punctuation and special characters, splits contractions,
    converts all words to lowercase, and returns a list of tokens.

    Args:
        sentence: A string to tokenize.

    Returns:
        A list of lowercase word tokens.
    """
    # Replace punctuation and special chars with space (keep letters, digits, apostrophes)
    text = re.sub(r"[^a-zA-Z0-9']", " ", sentence)
    # Split contractions by replacing apostrophe with space
    text = re.sub(r"'", " ", text)
    # Split on whitespace and lowercase
    return [word.lower() for word in text.split()]
