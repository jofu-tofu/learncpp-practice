# Editing a quiz

Open [index.html](index.html) in a browser to take the quizzes offline. Each file in [questions](questions/) is one chapter. Edit an existing file or copy it under a new name to add a chapter.

Use one level-one heading for the chapter. Each level-two heading starts a new question. Mark exactly one choice with `[x]`. Put the reasoning after `Explanation:` on its own line. You can use inline backticks for code or a fenced C++ block between the prompt and the choices.

~~~~markdown
# Chapter 1 — Variables

## What does this program fragment print?

```cpp
int seats{5};
int reserved{seats};
seats = 2;
std::cout << reserved;
```

- [ ] 2
- [x] 5
- [ ] 7

Explanation: reserved copied the value 5 before seats changed.
~~~~

After editing, run this command from the repository folder and refresh the page.

```powershell
python quizzes/build.py
```

The build uses Python's standard library and writes a standalone HTML page. To change the layout, edit [template.html](template.html) and run the same command. To link directly to a chapter, append its Markdown filename without the extension as the fragment, for example `index.html#01`.
