def is_valid_message(message: str, validation: str) -> bool:
    """
    Return True if each word in `message` starts with the corresponding
    letter in `validation` (case-insensitive), and the number of words
    equals the number of letters.
    """
    words = message.split() # More descriptive naming
    if len(words) != len(validation):
        return False

    for word, letter in zip(words, validation): # zip() allows for iteration over multiple lists/strings.
        if word[0].lower() != letter.lower(): # Makes only the letters checked lowercase
            return False

    return True

# ==True/==False is redundant as assert statements return True of False anyway.
assert is_valid_message("hello world", "hw")
assert is_valid_message("ALL CAPITAL LETTERS", "acl")
assert not is_valid_message("Coding challenge are boring.", "cca")
assert is_valid_message("The quick brown fox jumps over the lazy dog.", "TQBFJOTLD")
assert not is_valid_message("The quick brown fox jumps over the lazy dog.", "TQBFJOTLDT")