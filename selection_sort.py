'''selection sort for ascending order'''

# def selection_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         minimum_index = i
#         for j in range(i+1,n):
#             if arr[j] < arr[minimum_index]:
#                 minimum_index = j
#         arr[i] , arr[minimum_index] =  arr[minimum_index] , arr[i] 
#     return arr

# arr = [2,3,1,6,4,7,6]
# print(selection_sort(arr))


'''selection sort for descending order'''

# def selection_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         maximum_index = i
#         for j in range(i+1,n):                                     
#             if arr[j] > arr[maximum_index]:
#                 maximum_index = j
#         arr[i] , arr[maximum_index] = arr[maximum_index], arr[i]
#     return arr
# arr = [2,3,1,6,4,7,6]
# print(selection_sort(arr))
                
