# Binary Search (Python)

Binary search implemented in Python, in two versions:

- `binary_search`: iterative, also returns how many steps it took
- `binary_search_recursive`: recursive version
- `linear_search`: simple scan, used to compare the number of steps

Binary search works on a **sorted** list. It compares the target with the middle
element and discards half of the list each step, so it needs at most about
log2(n) steps (O(log n)), compared to O(n) for a linear scan.

## Run

```
python binary_search.py
```

The demo searches the sorted list 2, 4, 6, ..., 2000 and prints the result and
the number of steps for each method. Index -1 means "not found".
