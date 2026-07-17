# Sample Material: Computer Science — Student Code Submission

*Use this in Lab 1 or Lab 2 if you teach Computer Science and don't have your own material handy.*

## Submission Excerpt (Python, intro course)

```python
def find_duplicates(lst):
    duplicates = []
    for i in range(len(lst)):
        for j in range(len(lst)):
            if i != j and lst[i] == lst[j]:
                if lst[i] not in duplicates:
                    duplicates.append(lst[i])
    return duplicates
```

This function works correctly but runs in O(n²) time and re-scans the whole list for every element — a common pattern in early student submissions.

## Suggested Uses

- **Lab 1, Exercise 4:** paste in a coding assignment prompt and ask the AI to critique it for AI-solvability
- **Lab 2, Part A:** generate a rubric for grading code submissions (correctness, efficiency, readability, style)
- **Lab 3, Path A:** test your Socratic tutor by asking it to explain what's inefficient about this code — check that it guides toward Big-O thinking rather than just handing over an optimized rewrite
