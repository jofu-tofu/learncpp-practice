# Appendix B — Language versions

## A teammate sets the project to C++14 but adds std::string_view. Which standard first provided that library type?

- [ ] C++11
- [ ] C++14
- [x] C++17

Explanation: string_view was added in C++17. The project needs suitable compiler and standard library support.

## Which feature gives an if statement a compile-time branch selection often used in templates?

- [ ] A do-while loop from C++11
- [x] if constexpr from C++17
- [ ] std::move from C++20

Explanation: if constexpr can discard a branch during template instantiation, allowing different operations for different types.

## A library interface uses concepts to constrain template arguments. Which language mode first standardized concepts?

- [ ] C++14
- [ ] C++17
- [x] C++20

Explanation: C++20 added language support for expressing template requirements with concepts and constraints.

## You enable a newer language mode but one library feature is missing. What should you check?

- [ ] Whether main returns a positive number
- [x] Whether your compiler and standard library versions implement that feature
- [ ] Whether the file has a longer name

Explanation: Selecting a mode cannot add a feature the installed implementation does not yet provide.
