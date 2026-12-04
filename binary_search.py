"""Binary search: iterative and recursive versions, with a step counter."""


def binary_search(items, target):
    """Return (index, steps) of target in a sorted list, or (-1, steps)."""
    low, high = 0, len(items) - 1
    steps = 0

    while low <= high:
        steps += 1
        mid = (low + high) // 2

        if items[mid] == target:
            return mid, steps
        elif items[mid] < target:
            low = mid + 1      # target is in the right half
        else:
            high = mid - 1     # target is in the left half

    return -1, steps


def binary_search_recursive(items, target, low=0, high=None):
    """Recursive version. Returns the index of target, or -1."""
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1

    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return binary_search_recursive(items, target, mid + 1, high)
    return binary_search_recursive(items, target, low, mid - 1)


def linear_search(items, target):
    """Return (index, steps) using a simple scan, for comparison."""
    for steps, value in enumerate(items, start=1):
        if value == target:
            return steps - 1, steps
    return -1, len(items)


if __name__ == "__main__":
    numbers = list(range(2, 2001, 2))   # 2, 4, 6, ..., 2000 (sorted)

    for target in (2, 1000, 2000, 777):
        index, b_steps = binary_search(numbers, target)
        _, l_steps = linear_search(numbers, target)
        rec_index = binary_search_recursive(numbers, target)

        print(f"target={target:>4}  index={index:>4}  recursive={rec_index:>4}  "
              f"binary steps={b_steps:>2}  linear steps={l_steps:>4}")
