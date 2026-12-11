# Legacy chapter 22 — Working with strings

## What is the length of an ordinary std::string initialized from the literal "sun"?

- [ ] 4
- [ ] Its current capacity
- [x] 3

Explanation: The logical length counts the three characters. The trailing terminator is outside that length.

## A string reserves space for 100 characters. Its current length is 3. How many characters does iterating over the string visit?

- [ ] 100
- [ ] 101
- [x] 3

Explanation: Capacity describes storage available for growth. Iteration covers the actual string contents.

## Starting from "cart", you insert "s" at position 0. What is the result?

- [ ] sart
- [x] scart
- [ ] carts

Explanation: Insertion keeps the existing characters and places the new characters before the specified position.

## You append a suffix while holding a pointer to the original string's character storage. What concern arises if it reallocates?

- [ ] The string automatically shortens
- [x] The old pointer becomes invalid
- [ ] The suffix becomes a second independent string

Explanation: A larger buffer can replace the original one. Obtain a fresh pointer after a potentially invalidating modification.
