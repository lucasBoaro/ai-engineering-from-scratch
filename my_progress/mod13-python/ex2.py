import statistics
def median(a: list[float]) -> float | None:
    """Return the median of the list.
    
    If the list is empty, return None.
    If the list has an even number of elements, return the average of the two middle elements.
    If the list has an odd number of elements, return the middle element.
    """
    if not a:
        return None
    
    a = sorted(a)
    n = len(a)
    
    if n % 2 == 1:
        return a[n // 2]
    else:
        return (a[n // 2 - 1] + a[n // 2]) / 2.0

print(median([1, 2, 3, 4, 5]))
print(median([1, 2, 3, 4, 5, 6]))
print(statistics.median([1, 2, 3, 4, 5]))
print(statistics.median([1, 2, 3, 4, 5, 6]))