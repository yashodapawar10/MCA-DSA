
def counting_sort(arr):
    if len(arr) == 0:
        return arr

    max_value = max(arr)
    count = [0] * (max_value + 1)

    for num in arr:
        count[num] += 1

    index = 0

    for i in range(len(count)):
        while count[i] > 0:
            arr[index] = i
            index += 1
            count[i] -= 1

    return arr


arr = [4, 2, 2, 8, 3, 3, 1]

print("Original array:", arr)
print("Sorted array:", counting_sort(arr))
