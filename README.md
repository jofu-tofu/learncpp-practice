# LearnCpp practice

Keep each problem in its own folder under its chapter and lesson. Each folder holds one program, so you can build and test it on its own.

## Try the greeting

1. Open the [greeting exercise](chapter-00/0.4-introduction/greeting/README.md). Type your answer in the adjacent `main.cpp` and save it.
2. From the Windows Start menu, open **x64 Native Tools Command Prompt for VS 2022**. This terminal sets up the installed Microsoft C++ compiler.
3. Enter the exercise folder and compile your program.

```bat
cd /d "%USERPROFILE%\Github\learncpp-practice\chapter-00\0.4-introduction\greeting"
cl /nologo /EHsc /W4 /std:c++20 main.cpp /Fe:practice.exe
```

4. After a successful compile, run the program.

```bat
.\practice.exe
```

Compare what appears with the expected output in the exercise. After each edit, save and compile again before running. For a program that asks for input, type a test value and press Enter. Run it again to try another value.

## Start another problem

Copy the `template` folder into the chapter and lesson you are studying. Name the copy after the problem, for example `chapter-01/quiz/double-a-number`. Write the prompt and a few expected results in its `README.md`. Type your solution in its `main.cpp`.

Change into the new problem folder and use the same compile and run commands. If you split a problem across two source files, list both when compiling, for example `cl /nologo /EHsc /W4 /std:c++20 main.cpp math.cpp /Fe:practice.exe`.
