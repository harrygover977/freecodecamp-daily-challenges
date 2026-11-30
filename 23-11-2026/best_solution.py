def count_characters(sentence: str) -> list[str]:
    """Count each letter in `sentence`, case-insensitively.

    Non-letter characters (digits, spaces, punctuation) are ignored.
    Returns strings of the form "<letter> <count>", sorted alphabetically.
    """
    counts = {}
    for character in sentence.lower():
        if character.isalpha():
            counts[character] = counts.get(character, 0) + 1 # The .get() method replaces the need for the if/else statement

    result = []
    print(sorted(counts))
    for letter in sorted(counts): # sorted() already returns a list removing the extra dictionary conversion 
        result.append(f"{letter} {counts[letter]}") # f-string a typically the prefered format
    return result

assert count_characters("hello world") == ["d 1", "e 1", "h 1", "l 3", "o 2", "r 1", "w 1"]
assert count_characters("I love coding challenges!") == ["a 1", "c 2", "d 1", "e 3", "g 2", "h 1", "i 2", "l 3", "n 2", "o 2", "s 1", "v 1"]
assert count_characters("// TODO: Complete this challenge ASAP!") == ["a 3", "c 2", "d 1", "e 4", "g 1", "h 2", "i 1", "l 3", "m 1", "n 1", "o 3", "p 2", "s 2", "t 3"]                                    
