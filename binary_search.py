def binary_search(arr,target):
    start = 0
    end = len(arr) - 1
    while start <= end:
        mid = (start + end)//2
        if arr[mid] == target:
            return mid
        elif arr[mid] > target:
            end = mid -1
        elif(arr[mid]< target):
            start = mid +1
    return False
arr1 = [1,2,3,4,6,7]
target1 = 10
print(binary_search(arr1,target1))

""" Binary Search Using Recurssion"""

# def Binary_search(arr,target,start,end):
#     if start > end:
#         return False
#     mid = (start+end) // 2
#     if arr[mid] == target:
#         return mid
#     elif target < arr[mid]:
#         return Binary_search(arr, target,start,end -1)
#     else:
#         return Binary_search(arr, target,mid+1,end)
# arr = [1,2,3,4,5,6]
# print(Binary_search(arr,4,0,len(arr)-1))