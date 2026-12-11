# Section F — Compile-time functions

## A constexpr function receives an integer just read from input. Can it be called?

- [ ] No, all calls must be constant expressions
- [ ] Only if the integer happens to be zero
- [x] Yes, in an ordinary runtime expression

Explanation: constexpr allows compile-time evaluation when the requirements are met. An ordinary call may run at runtime.

## What does `constexpr int n{square(5)};` require from the initializer?

- [ ] It must print the result during compilation
- [ ] It must allocate storage on the heap
- [x] It must be a constant expression

Explanation: The declaration requires a value that can be evaluated during constant evaluation.

## A consteval function receives a runtime variable in a direct call from main. What happens?

- [ ] It silently becomes constexpr
- [x] The program is ill-formed
- [ ] The compiler asks for the input at build time

Explanation: This immediate invocation must produce a constant expression. Runtime input cannot supply it.

## A constexpr function branches. An operation forbidden in constant evaluation appears only on the branch the call skips. Which part matters when evaluating that call?

- [ ] Every operation on every path must execute
- [x] The path actually evaluated, assuming the definition itself is valid
- [ ] Only the function name

Explanation: Constant evaluation follows control flow. A valid definition can support some constant calls even when other calls take a runtime-only path.

## A function has one int parameter and is marked constexpr. Inside the function, can you generally declare a constexpr local initialized directly from that parameter?

- [x] No, the parameter is not itself a constant expression there
- [ ] Yes, every parameter of a constexpr function is constexpr
- [ ] Only if the parameter is named value

Explanation: A call may be evaluated at compile time, yet the function definition must also make sense for calls with other arguments.

## You need to reject an incorrect compile-time result while building. Which tool expresses that intent?

- [ ] A print statement in main
- [ ] A comment with the expected result
- [x] static_assert on the constant expression

Explanation: A false static assertion makes the build fail, so the check runs before any executable is used.

## Which declaration requires a constant-expression initializer?

```cpp
constexpr int twice(int n) { return n * 2; }
int a{twice(4)};
constexpr int b{twice(4)};
```

- [ ] Both
- [ ] Neither
- [x] Only b

Explanation: The compiler may precompute a too. Only b imposes the language requirement.
