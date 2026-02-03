def zattiriSort(array):
    n = len(array)

    # Work on a copy to avoid mutating input
    arrayCopy = array.copy()

    # At most n-1 swaps are needed
    result = trySwaps(arrayCopy, n - 1)

    return result


def trySwaps(array, depth):
    # Base case: sorted array
    if isSorted(array):
        return array.copy()

    # Base case: no swaps left
    if depth == 0:
        return None

    n = len(array)

    for i in range(n):
        for j in range(i + 1, n):
            # Apply swap
            array[i], array[j] = array[j], array[i]

            result = trySwaps(array, depth - 1)
            if result is not None:
                return result

            # Backtrack in case this swap didn't lead to a solution
            array[i], array[j] = array[j], array[i]

    return None


def isSorted(array):
    for i in range(len(array) - 1):
        if array[i] > array[i + 1]:
            return False
    return True