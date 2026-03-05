# def linear_search(arr, target):
#     for i in range(0, len(arr)):
#         if arr[i] == target:
#             print("found")
#             return
#     print("invalid number")
# arr1 = [1,2,3,4,5,6]
# target1 = 5
# linear_search(arr1, target1)

""" linear search using recussion """
def linear_search(arr,target,index = 0):
    if index == len(arr):
        return False
    if arr[index] == target:
        return True
    return linear_search(arr,target,index+1)
arr = [2,3,1,4]
print(linear_search(arr,2))