def count_characters(sentence: str) -> list[str]:
    """Return an array of letters and their count in sentence."""
    count_dict = {}
    character_count = []
    sentence_lowercase = sentence.lower()
    for character in sentence_lowercase:
        if character.isalpha():
            if character in count_dict:
                count_dict[character] += 1
            else:
                count_dict[character] = 1
            
    sorted_count_dict = dict(sorted(count_dict.items()))
    
    for key, value in sorted_count_dict.items():
        character_count.append(key + " " + str(value))
    return character_count

assert count_characters("hello world") == ["d 1", "e 1", "h 1", "l 3", "o 2", "r 1", "w 1"]
assert count_characters("I love coding challenges!") == ["a 1", "c 2", "d 1", "e 3", "g 2", "h 1", "i 2", "l 3", "n 2", "o 2", "s 1", "v 1"]
assert count_characters("// TODO: Complete this challenge ASAP!") == ["a 3", "c 2", "d 1", "e 4", "g 1", "h 2", "i 1", "l 3", "m 1", "n 1", "o 3", "p 2", "s 2", "t 3"]                                    
    
    
    