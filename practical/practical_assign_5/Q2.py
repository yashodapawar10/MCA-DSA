partition_count = 0
swap_count = 0


def partition(arr, low, high):
    global swap_count

    pivot = arr[low]
    i = low + 1
    j = high

    while True:
        # Move i right while elements are smaller than or equal to pivot
        while i <= j and arr[i] <= pivot:
            i += 1

        # Move j left while elements are greater than pivot
        while i <= j and arr[j] > pivot:
            j -= 1

        # If pointers cross, stop partitioning
        if i > j:
            break

        # Swap out-of-place elements on left and right sides
        arr[i], arr[j] = arr[j], arr[i]
        swap_count += 1

    # Place pivot into its sorted position at index j
    if low != j:
        arr[low], arr[j] = arr[j], arr[low]
        swap_count += 1

    return j


def quick_sort(arr, low, high):
    global partition_count

    if low < high:
        partition_count += 1
        pi = partition(arr, low, high)

        quick_sort(arr, low, pi - 1)   # Sort left subarray
        quick_sort(arr, pi + 1, high)  # Sort right subarray



n = int(input("Enter the length of the array: "))
arr = []

for _ in range(n):
    arr.append(int(input("Enter element: ")))

if n > 0:
    quick_sort(arr, 0, n - 1)

print("Sorted array:", arr)
print("Number of partitions:", partition_count)
print("Number of swaps:", swap_count)