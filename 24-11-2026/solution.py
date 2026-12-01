def is_valid_message(message: str, validation: str) -> bool:
    """
    Returns True if the letters in validation match the first letters
    of the words in message.
    """
    validation_lowercase = validation.lower()
    message_list = message.lower().split()
    if len(message_list) != len(validation_lowercase):
        return False
    else:
        for i in range(len(message_list)):
            if message_list[i][0] != validation_lowercase[i]:
                return False
    return True
                
assert is_valid_message("hello world", "hw") == True
assert is_valid_message("ALL CAPITAL LETTERS", "acl") == True
assert is_valid_message("Coding challenge are boring.", "cca") == False
assert is_valid_message("The quick brown fox jumps over the lazy dog.", "TQBFJOTLD") == True
assert is_valid_message("The quick brown fox jumps over the lazy dog.", "TQBFJOTLDT") == False