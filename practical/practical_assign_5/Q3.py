def Bubble_Sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr
 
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


n= int(input("Enter the number of elements: "))
arr_q3 = []

for i in range(n):
    arr_q3.append(int(input("Enter element: ")))

sorted= Bubble_Sort(arr_q3.copy())
print("Sorted array (Bubble Sort):", sorted)

target = int(input("Enter element to search: "))
index = binary_search(sorted, target)

if index != -1:
    print(f"Element {target} found at index {index} (in the sorted array).")
else:
    print(f"Element {target} not found in the array.")