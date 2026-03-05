# def print_number(n):
#     if n == 0:
#         return
#     print_number(n-1)
#     print(n)
# print(print_number(5))

# def sum_n_natural(n):
#     if n ==0:
#         return 0
#     return n+sum_n_natural(n-1)
    
# print(sum_n_natural(20))

# def factorial(n):
#     if n == 1 :
#         return 1
#     return n*factorial(n-1)
# print(factorial(5))

# def power(a,b):
#     if b==0:
#         return 1
#     return a* power(a,b-1)
# print(power(4,2))

# def reverse_string(s):
#     if s == "":
#         return s
#     return reverse_string(s[1:]) + s[0]
# text = "hello"
# print(reverse_string(text))

# def printing_array(arr,index=0):
#     if index == len(arr):
#         return
#     print(arr[index])
#     return printing_array(arr,index+1)
# arr = ["h","e","l","l","o"]
# print(printing_array(arr))


# def sum_of_array_elements(arr, index=0):
#     # Base case
#     if index == len(arr):
#         return 0

#     # Recursive case
#     return arr[index] + sum_of_array_elements(arr, index + 1)


# arr = [10, 20, 30, 40]
# print(sum_of_array_elements(arr))


# def max_in_array(arr,index = 0):
#     if index == len(arr)-1:
#         return arr[index]
#     return max(arr[index],max_in_array(arr,index+1))
# arr = [10,30,20,40]
# print(max_in_array(arr))

# arr = 'bob'
# if arr == arr[::-1]:
#     print("palindrome")
# else:
#     print("not")


# def palindrome(arr,left= 0,right = None):
#     if right is None:
#         right = len(arr)-1
#     if arr[left] >= arr[right]:
#         return True
#     if arr[left]!=arr[right]:
#         return False
#     return palindrome(arr,left +1, right -1)
# arr = 'madam'
# print(palindrome(arr))


# def first_occurance(arr,target,index = 0):
#     if arr[index] == len(arr):
#         return -1
#     if arr[index] == target:
#         return index
#     return first_occurance(arr,target,index+1)
# arr = [2,4,1,5,3,3,5,3]
# print(first_occurance(arr,3))

# def last_occurance(arr,target):
#     index = len(arr)-1
#     if arr[index] <0:
#         return -1
#     if arr[index] == target:
#         return index
#     return last_occurance(arr,target,index-1)
# arr = [2,4,1,5,3,3,5,3]
# print(last_occurance(arr,3))


# def check_array_is_sorted(arr,index=0):
#     if index == len(arr)-1:
#         return True
#     if arr[index] > arr[index + 1]:
#         return False
#     return check_array_is_sorted(arr,index +1)
# arr = [3,2,1]
# print(check_array_is_sorted(arr))


# n = int(input(" enter"))
# a= 0
# b =1
# while n>0:
#     print(a)
#     c = a+b
#     a=b
#     b = c
#     n = n-1

# def fibbonocci_number(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return fibbonocci_number(n-1)+fibbonocci_number(n-2)
# n = 6
# print(fibbonocci_number(n))


# def fibocci_series(n):
#     def helper(a,b,count):
#         if count == n:
#             return True
#         print(a, end = "")
#         return helper(b,a+b,count+1)
#     helper(0,1,0)


# def fibonacci(n):
#     if n <= 1:
#         return n
#     return fibonacci(n-1) + fibonacci(n-2)

# for i in range(4):
#     print(fibonacci(i), end=" ")
