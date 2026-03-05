def quick_sort(arr):
    if len(arr)<=1:
        return arr
    pivot = arr[len(arr)-1]
    left = []
    right = []
    mid = []
    for x in arr:
        if x < pivot:
            left.append(x)
        elif x == pivot:
            mid.append(x)
        else:
            right.append(x)
    return quick_sort(left) + mid + quick_sort(right)
arr = [7,1,5,3,6,4,2]
print(quick_sort(arr))
