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
    
    return sequence == fizz_buzz_sequence # Automatically returns True or False