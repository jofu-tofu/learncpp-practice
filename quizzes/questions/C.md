# Appendix C — Putting the course together

## You finish the lessons and want to build a text-based scorekeeper. Which first milestone gives a useful testable program?

- [ ] Implement every future feature before running anything
- [x] Read one score and display it correctly
- [ ] Choose every class name before defining the behavior

Explanation: A small working path connects input, state, and output. You can add features while keeping that path testable.

## The scorekeeper now averages many scores. Which input forces a design decision before division?

- [ ] Two positive scores
- [ ] A single score of ten
- [x] An empty score list

Explanation: With zero scores the denominator is zero. Decide how the interface should report the missing average.

## A helper should inspect the stored names without owning or changing them. Which parameter best expresses that?

- [ ] A copy of the entire collection in every case
- [ ] A mutable global collection
- [x] A const reference to the collection

Explanation: The reference avoids copying, and const limits changes through that parameter. The caller remains responsible for the collection's lifetime.

## You replace the storage type and the output changes for an old input. What is your best first comparison?

- [x] Run the same small input against the agreed expected output
- [ ] Rename the new container
- [ ] Assume the new output is better

Explanation: A fixed example separates an intended behavior change from a regression and gives you a repeatable debugging case.
