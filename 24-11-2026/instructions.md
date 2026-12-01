# Message Validator

Given a message string and a validation string, determine if the message is valid.

## Criteria
- A message is valid if each word in the message starts with the corresponding letter in the validation string, in order.
- Letters are case-insensitive.
- Words in the message are seperated by single spaces.

## Tests
1. "hello world", "hw" -> True
2. "ALL CAPITAL LETTERS", "acl" -> True
3. "Coding challenge are boring.", "cca" -> False
4. "The quick brown fox jumps over the lazy dog.", "TQBFJOTLD" -> true
5. "The quick brown fox jumps over the lazy dog.", "TQBFJOTLDT" -> False
