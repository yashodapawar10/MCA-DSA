partition_count = 0
comparison_count = 0


def merge_sort(arr):
    global partition_count

    if len(arr) <= 1:
        return arr

    # Splitting a list of length greater than 1 counts as one partition
    partition_count += 1

    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    #Recursively sorts both halves
    left = merge_sort(left)
    right = merge_sort(right)

    return merge(left, right) #Passes both sorted halves to merge to combine them into one sorted list


def merge(left, right):
    global comparison_count

    i = 0
    j = 0
    result = []

    while i < len(left) and j < len(right): #Runs while both halves still have unmerged elements
        # One element comparison between left and right
        comparison_count += 1
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result



arr = [28, 17, 44, 5, 10, 81, 11]
sorted_arr = merge_sort(arr)

print("Original array:", arr)
print("Sorted array:", sorted_arr)
print("Number of partitions:", partition_count)
print("Number of comparisons:", comparison_count)
