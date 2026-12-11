# Appendix A — Working with libraries

## The compiler cannot find the library's header. Which setting should you inspect first?

- [ ] Runtime library search directories only
- [ ] The executable's title
- [x] Include search directories

Explanation: Headers are needed during compilation. The include path tells the preprocessor where to look.

## The header is found, but calls to library functions fail with unresolved symbols. What probably still needs configuring?

- [ ] The console font
- [x] The library passed to the linker
- [ ] The source file extension of main

Explanation: Declarations describe the interface. Definitions must also be available when the program links.

## A program links successfully but cannot start on another machine because a DLL is missing. What dependency is absent?

- [ ] The original header text
- [ ] The IDE project name
- [x] A runtime shared library

Explanation: Dynamic linking leaves a runtime dependency. The loader must find a compatible library.

## A prebuilt library targets a different CPU architecture from your executable. Which change addresses the mismatch?

- [x] Use a compatible build of the library or retarget the application
- [ ] Rename the library file
- [ ] Add another include guard

Explanation: The machine code and binary conventions must match the target. File names cannot bridge the architectures.
