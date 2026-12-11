# Legacy chapter 21 — Standard library containers and algorithms

## You need contiguous storage with fast indexed access and a length that can grow. Which standard container fits?

- [x] std::vector
- [ ] std::list
- [ ] std::map

Explanation: A vector stores its ordinary elements contiguously and supports constant-time indexing.

## Which operation is typically inefficient on a linked list?

- [ ] Advancing to the next element
- [x] Accessing the element at a numeric position
- [ ] Inserting at an already known position

Explanation: A list must follow links to reach a position. It has no constant-time indexed access.

## Why pass begin and end to a standard algorithm instead of passing only the container?

- [ ] It forces the algorithm to copy every element
- [x] The algorithm can operate on a subrange
- [ ] Every range must end at the container's last element

Explanation: Iterators describe the portion to process. The same algorithm can work with many compatible ranges.

## An algorithm modifies elements in a range. May you pass iterators that yield only const references?

- [ ] Yes, all algorithms ignore const
- [x] No, if the algorithm needs to write through them
- [ ] Only for an empty container at runtime

Explanation: The iterator must support the operations required by the algorithm. A read-only iterator cannot supply writable elements.
