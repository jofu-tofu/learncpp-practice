# LearnCpp practice

Open the [course index](COURSE.md) to find your current lesson. A **Practice** link opens its local worksheet. Type code in the question's folder, or write directly on the sheet when the question asks you to explain something or predict output.

## Chapter quizzes

Open [the quiz page](quizzes/index.html) in your browser, pick a chapter, and check one answer at a time. In VS Code you can right-click the HTML file, choose **Reveal in File Explorer**, then double-click it. The quizzes work offline. Your answers stay available as you switch chapters until you reload or close the page.

These are original practice questions for this repo. The linked LearnCpp worksheets still point to the site’s own exercises. See [editing quizzes](quizzes/README.md) to change a question or add your own.

## Build and run in VS Code

Open the repository as a folder. Open and save a source file in the exercise, then press **Ctrl+Shift+B**. VS Code compiles all the C++ source files beside that exercise’s `main.cpp` and runs the program in the integrated terminal after a successful build. Type any input there. The same shortcut works in new exercise folders.

## Compile your first program by hand

1. Follow [lesson 0.7](chapter-00/0.7/README.md) and write your first program in its `main.cpp`.
2. From the Windows Start menu, open **x64 Native Tools Command Prompt for VS 2022**. This terminal sets up the installed Microsoft C++ compiler.
3. Enter the exercise folder and compile your program.

```bat
cd /d "%USERPROFILE%\Github\learncpp-practice\chapter-00\0.7\program"
cl /nologo /EHsc /W4 /std:c++20 main.cpp /Fe:practice.exe
```

4. After a successful compile, run the program.

```bat
.\practice.exe
```

Compare what appears with the expected output for that exercise. After each edit, save and compile again before running. For a program that asks for input, type a test value and press Enter. Run it again to try another value.

For another exercise, change into its folder before compiling. When the question uses several source files, list each one in the same command, for example `cl /nologo /EHsc /W4 /std:c++20 main.cpp io.cpp /Fe:practice.exe`.

## Add a problem of your own

Copy the `template` folder into the chapter and lesson you are studying. Name the copy after the problem, for example `chapter-01/quiz/double-a-number`. Write the prompt and a few expected results in its `README.md`. Type your solution in its `main.cpp`.
