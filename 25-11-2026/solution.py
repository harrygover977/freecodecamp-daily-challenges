def fizz_buzz(n: int) -> list[int]:
    """
    Return a list of numbers counting up to n (inclusive) where,
    - multiples of 3 are replaced with "Fizz"
    - multiples of 5 are replaced with "Buzz"
    - multiples of 3 and 5 are replaced with "FizzBuzz"
    """
    fizzbuzz_integers = []
    for i in range(1, n+1):
        if i % 3 == 0 and i % 5 == 0:
            fizzbuzz_integers.append("FizzBuzz")
        elif i % 3 == 0:
            fizzbuzz_integers.append("Fizz")
        elif i % 5 == 0:
            fizzbuzz_integers.append("Buzz")
        else:
            fizzbuzz_integers.append(i)
    return fizzbuzz_integers

assert fizz_buzz(2) == [1, 2]
assert fizz_buzz(4) == [1, 2, "Fizz", 4]
assert fizz_buzz(8) == [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8]
assert fizz_buzz(20) == [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8,
                         "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz",
                         16, 17, "Fizz", 19, "Buzz"]
assert fizz_buzz(50) == [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz",
                         11, "Fizz", 13, 14, "FizzBuzz", 16, 17, "Fizz", 19, "Buzz",
                         "Fizz", 22, 23, "Fizz", "Buzz", 26, "Fizz", 28, 29, "FizzBuzz",
                         31, 32, "Fizz", 34, "Buzz", "Fizz", 37, 38, "Fizz", "Buzz", 41,
                         "Fizz", 43, 44, "FizzBuzz", 46, 47, "Fizz", 49, "Buzz"]