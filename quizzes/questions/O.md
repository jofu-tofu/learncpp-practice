# Section O — Bits and flags

## In an unsigned four-bit pattern 0101, which bit is set at index 0?

- [ ] The leftmost 0
- [x] The rightmost 1
- [ ] The middle 1

Explanation: Bit positions are counted from the least significant bit, which is written on the right.

## You want to enable a flag even if it is already enabled. Which operation with a one-bit mask fits?

- [x] OR
- [ ] XOR
- [ ] AND

Explanation: OR forces the masked bit to one and preserves the other bits. XOR would toggle an already enabled flag off.

## Which operation tests whether a particular flag is present without modifying it?

- [ ] Assign the mask to the flags
- [ ] Add the mask and compare with zero
- [x] Compare the bitwise AND with zero

Explanation: AND isolates the selected bits. With a single-bit mask, a nonzero result means the flag is set.

## What happens when you XOR the same mask into a value twice?

- [ ] The masked bits stay set
- [ ] Every bit becomes zero
- [x] The original value returns

Explanation: Each selected bit flips twice. All other bits are unchanged both times.

## What is unsigned binary 101100 shifted right by two?

- [x] 1011
- [ ] 1100
- [ ] 10110000

Explanation: The two least significant bits drop away. The remaining bits represent eleven.

## A mask selects two flags. Which condition requires both flags to be set?

- [ ] `(flags & mask) != 0`
- [ ] `flags == mask` in all cases
- [x] `(flags & mask) == mask`

Explanation: The masked result must contain every selected bit. Comparing the whole flags value would also forbid unrelated flags.
