def fizz_buzz(n: int) -> list[int | str]: # the returned list can also contain strings
    """
    Return a list of numbers counting up to n (inclusive) where,
    - multiples of 3 are replaced with "Fizz"
    - multiples of 5 are replaced with "Buzz"
    - multiples of 3 and 5 are replaced with "FizzBuzz"
    """
    rules = ((3, "Fizz"), (5, "Buzz"))
    result = []

    for i in range(1, n + 1):
        word = ""
        for divisor, text in rules: # Performs the check for all cases using one if statement and can be scaled
            if i % divisor == 0:
                word += text

        if word:
            result.append(word)
        else:
            result.append(i)

    return result