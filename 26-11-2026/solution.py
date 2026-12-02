def is_fizz_buzz(sequence: list[int | str]) -> bool:
    """
    Return True if the sequence is identical to the correct
    fizz buzz sequence for n = len(sequence).
    """
    rules = ((3, "Fizz"), (5, "Buzz"))
    fizz_buzz_sequence = []
    for i in range(1, len(sequence) + 1):
        word = ""
        for divisor, text in rules:
            if i % divisor == 0:
                word += text
        
        if word:
            fizz_buzz_sequence.append(word)
        else:
            fizz_buzz_sequence.append(i)
    
    if sequence == fizz_buzz_sequence:
        return True
    return False

assert is_fizz_buzz([1, 2, "Fizz", 4])
assert not is_fizz_buzz([1, 2, 3, 4])
assert not is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", 7])
assert not is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, 
                         "Fizz", "Buzz",11, "Fizz", 13, "FizzBuzz"])
assert not is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz",
                     "Buzz", 11, "Fizz", 13, "Fizz"])
assert not is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8,
                     "Fizz", "Buzz", 11, "Fizz", 13, "Buzz"])
assert is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz",
                     11, "Fizz", 13, 14, "FizzBuzz", 16, 17, "Fizz", 19, "Buzz",
                     "Fizz", 22, 23, "Fizz", "Buzz", 26, "Fizz", 28, 29, "FizzBuzz",
                     31, 32, "Fizz", 34, "Buzz", "Fizz", 37, 38, "Fizz", "Buzz", 41,
                     "Fizz", 43, 44, "FizzBuzz", 46, 47, "Fizz", 49, "Buzz"])