# AI Coding – Generative AI Portfolio

## 1. Objective
To understand how Generative AI helps generate, debug and improve Python programs.

## 2. AI-Generated Python Code

```python
numbers = [10, 20, 30, 40, 50]

total = sum(numbers)

if len(numbers) > 0:
    average = total / len(numbers)
    print("Total:", total)
    print("Average:", average)
else:
    print("No numbers available to calculate average.")
```

## 3. Sample Output

```text
Total: 150
Average: 30.0
```

## 4. Bug Identified

The original code attempted to divide by the length of the list without checking whether the list was empty. This could cause a ZeroDivisionError.

## 5. Corrected Code

```python
numbers = []

if len(numbers) > 0:
    total = sum(numbers)
    average = total / len(numbers)
    print("Total:", total)
    print("Average:", average)
else:
    print("No numbers available to calculate average.")
```

## 6. Sample Output After Fix

```text
No numbers available to calculate average.
```

## 7. How I Found the Bug

I tested the program using an empty list. The original code caused a division-by-zero error. I identified the problem and added an if-else condition.

## 8. Result

The corrected program works with both non-empty and empty lists without causing a division-by-zero error.

## 9. What I Learned

I learned how Generative AI can assist with Python programming, debugging and code improvement. I also learned the importance of testing AI-generated code.
