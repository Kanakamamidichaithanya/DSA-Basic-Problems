def insertion_sort(arr):
    n = len(arr)
    for i in range(1,n):
        key = arr[i]
        j = i-1
        while j>=0 and key < arr[j] :
            arr[j+1],arr[j] = arr[j] , arr[j+1]
            j -=1
    return arr
arr = [3,2,1,6,4,7,6]
print(insertion_sort(arr))