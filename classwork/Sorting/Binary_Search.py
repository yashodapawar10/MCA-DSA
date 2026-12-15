def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid  # Target found, return its index

        elif arr[mid] < target:
            low = mid + 1  # Discard left half

        else:
            high = mid - 1  # Discard right half

    return -1  # Target is not in the list