"linear search"

# def binary_search(arr,x):
#     n = len(arr)
#     start = 0
#     end = len(arr) -1
#     while start <= end:
#         mid = (start+end)//2
#         if arr[mid] == x:
#             return "found"
#         elif x < arr[mid]:
#             end = arr[mid] -1
#         elif x > arr[mid]:
#             start = mid+1
#     return False
# arr = [1,2,3,4,6,7]
# x = 10
# print(binary_search(arr,x))

# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         for j in range(0,n-1-i):
#             if arr[j] > arr[j+1]:
#                 arr[j] , arr[j+1] = arr[j+1], arr[j]
#     return arr
# arr = [4,1,6,2,7,3]
# print(bubble_sort(arr))

# def selection_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         minimum_index = i
#         for j in range(i+1,n):
#             if arr[j] < arr[minimum_index]:
#                 minimum_index = j
#         arr[i] , arr[minimum_index] = arr[minimum_index], arr[i]
#     return arr
# arr = [4,1,6,2,7,3]
# print(selection_sort(arr))


# def insertion_sort(arr):
#     n = len(arr)
#     for i in range(1,n):
#         key = arr[i]
#         j = i-1
#         while j>=0 and key < arr[j]:
#             arr[j+1],arr[j] = arr[j] , arr[j+1]
#             j -=1
#     return arr
# arr = [4,1,6,2,7,3]
# print(insertion_sort(arr))



# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr
#     n = len(arr)
#     mid = len(arr) // 2
#     left = merge_sort(arr[:mid])
#     right = merge_sort(arr[mid:])
#     return merge(left,right)

# def merge(left,right):
#     i = j =0
#     result = []
#     while i < len(left) and j < len(right):
#         if left[i] < right[j]:
#             result.append(left[i])
#             i +=1
#         elif left[i] > right[j]:
#             result.append(right[j])
#             j+=1
#     result.extend(left[i:])
#     result.extend(right[j:])
#     return result
# arr = [7,5,6,3,4,1,2]
# print(merge_sort(arr))



# def quick_sort(arr):
#     if len(arr)<=1:
#         return arr
#     pivot = len(arr)-1// 2
#     mid = []
#     left = []
#     right = []
#     for x in arr:
#         if x<pivot:
#             left.append(x)
#         elif x ==pivot:
#             mid.append(x)
#         else:
#             right.append(x)
#     return quick_sort(left) + mid + quick_sort(right)
# arr = [7,5,6,3,4,1,2]
# print(quick_sort(arr))


# def bubbble_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         for j in range(i+1,n):
#             if arr[i] < arr[j]:
#                 arr[i] , arr[j] = arr[j] , arr[i]
#     return arr
# arr = [7,5,6,3,4,1,2]
# print(bubbble_sort(arr))
        

# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         for j in range(0,n-1-i):
#             if arr[j] > arr[j+1]:
#                 arr[j] , arr[j+1] = arr[j+1], arr[j]
#     return arr
# arr = [7,5,6,3,4,1,2]
# print(bubble_sort(arr))

# def selection_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         minimum_index = i
#         for j in range(i+1,n):
#             if arr[minimum_index] < arr[j]:
#                 minimum_index = j
#     return arr
# arr = [7,5,6,3,4,1,2]
# print(selection_sort(arr))


# def insertion_sort(arr):
#     n = len(arr)
#     for i in range(1,n):
#         key = arr[i]
#         j = i-1
#         while j>=0 and key < arr[j]:
#             arr[j+1] , arr[j] = arr[j] , arr[j+1]
#             j-=1
#     return arr
# arr = [7,5,6,3,4,1,2]
# print(insertion_sort(arr))


# def merge_sort(arr):
#     if len(arr) <=1:
#         return arr
#     mid = len(arr) // 2
#     left = merge_sort(arr[:mid])
#     right = merge_sort(arr[mid:])
#     return merge(left,right)
# def merge(left,right):
#     i = j =0
#     result = []
#     while i < len(left) and j < len(right):
#         if left[i] < right[j]:
#             result.append(left[i])
#             i+=1
#         else:
#             result.append(right[j])
#             j+=1
#     result.extend(left[i:])
#     result.extend(right[j:])
#     return result
# arr = [7,5,6,3,4,1,2]
# print(merge_sort(arr))

# def quick_sort(arr):
#     if len(arr) <=1:
#         return arr
#     left = []
#     right = []
#     mid = []
#     pivot = arr[len(arr)//2]
#     for x in arr:
#         if pivot < x:
#             left.append(x)
#         elif pivot == x:
#             mid.append(x)
#         else:
#             right.append(x)
#     return quick_sort(left) + mid + quick_sort(right)

# arr = [7,5,6,3,4,1,2]
# print(quick_sort(arr))



# def Bubble_sort(arr,n):
#     if n == 1:
#         return arr
#     for i in range(0,n-1):
#         if arr[i] > arr[i+1]:
#             arr[i] , arr[i+1] = arr[i+1] , arr[i]
#     return Bubble_sort(arr, n-1)
# arr = [7,5,6,3,4,1,2]
# n = len(arr)
# print(Bubble_sort(arr,n))

# def largest(arr):
#     n = len(arr)
#     for i in range(0,n):
#         maximum_index = 0
#         if arr[i] > arr[maximum_index]:
#             maximum_index = i
#     return arr[maximum_index]
# arr = [7,5,6,3,4,1,2]
# print(largest(arr))

# def bubble_sort(arr):
#     n = len(arr)
#     rev=[]
#     for i in range(0,n-1):
#         for j in range(0,n-i-1):
#             if arr[j] > arr[j+1]:
#                 arr[j] , arr[j+1] = arr[j+1] , arr[j]
#                 rev.append(arr[j])
#     return rev
# arr = [7,5,6,3,4,1,2]
# print(bubble_sort(arr))


# def sort_zeros_ones(arr):
#     zeros = arr.count(0)
#     ones = arr.count(1)

#     for i in range(zeros):
#         arr[i] = 0
#     for i in range(zeros, zeros + ones):
#         arr[i] = 1

#     return arr
# arr = [1,0,0,1,0,0,1]
# print(sort_zeros_ones(arr))



# def palindrome(upperlimit,lowerlimit):
#     number = []
#     for i in range(lowerlimit,upperlimit+1):
#         rev = 0
#         temp = i
#         while temp > 0:
#             digit = temp%10
#             rev = rev*10 + digit
#             temp = temp//10
#         if rev == i:
#             number.append(i)
#     return number
# lowerlimit = 10
# upperlimit = 90
# print(palindrome(upperlimit,lowerlimit))


# def palindrome(upperlimit,lowerlimit):
#     number = []
#     for i in range(lowerlimit,upperlimit+1):
#         if str(i) == str(i)[::-1]:
#             number.append(i)
#     return number
# lowerlimit = 10
# upperlimit = 90
# print(palindrome(upperlimit,lowerlimit))


# def palindrome(arr,left= 0,right = None):
#     if right is None:
#         right = len(arr)-1
#     if arr[left] == arr[right]:
#         return True
#     if arr[left]!=arr[right]:
#         return False
#     return palindrome(arr,left +1, right -1)
# arr = 'bob'
# print(palindrome(arr))


# def carries(num1,num2):
#     count = 0
#     carrie = 0
#     while num1 >0 and num2>0:
#         digit1 = num1%10
#         digit2 = num2%10
#         if digit1 + digit2 + carrie>=10:
#             carrie = 1
#             count +=1
#         else:
#             carrie = 0
#         num1 = num1//10
#         num2 = num2//10
#     return count
# print(carries(113,678))

# def sum_product(arr):
#     n = len(arr)
#     for i in arr:
#         for j in arr:
#             if i+j == 18 and i*j == 80:
#                 return i,j
# arr = [11,2,3,8,10,11,15,7]
# print(sum_product(arr))


# def sum_mul(arr):
#     seen = set()
#     for x in arr:
#         y = 18-x
#         if y in seen and x*y == 80:
#             return x,y
#         seen.add(x)
#     return None
# arr = [11,2,3,8,10,11,15,7]
# print(sum_mul(arr))


# def anagram(str1,str2):
#     alphabets = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
#     count = 0
#     for i in str1:
#         if i in alphabets:
#             count +=1
#     for j in str2:
#         if j in str2:
#             count -=1
#     if count ==0:
#         return 'an a anagram'
#     else:
#         return "not an anagram"
# print(anagram("madam","mada"))


# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         for j in range(0,n-i-1):
#             if arr[j] > arr[j+1]:
#                 arr[j] , arr[j+1] =  arr[j+1],arr[j] 
#     return arr
# arr = [7,1,3,2,5,4,6]
# print(bubble_sort(arr))

# def selection_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         maximimum_index = i
#         for j in range(i+1,n):
#             if arr[j] > arr[maximimum_index]:
#                 maximimum_index = j
#             arr[j] , arr[maximimum_index] = arr[maximimum_index] , arr[j]
#     return arr
# arr = [7,1,3,2,5,4,6]
# print(selection_sort(arr))

# def insertion_sort(arr):
#     n = len(arr)
#     for i in range(1,n):
#         key = arr[i]
#         j = i-1
#         while j >= 0 and key < arr[j]:
#             arr[j+1],arr[j] = arr[j] , arr[j+1]
#             j = j-1
#     return arr
# arr = [7,1,3,2,5,4,6]
# print(insertion_sort(arr))


# def quick_sort(arr):
#     if len(arr)<=1:
#         return arr
#     pivot = arr[len(arr)-1]
#     left = []
#     right = []
#     mid = []
#     for x in arr:
#         if x < pivot:
#             left.append(x)
#         elif x == pivot:
#             mid.append(x)
#         else:
#             right.append(x)
#     return quick_sort(left) + mid + quick_sort(right)
# arr = [7,1,3,2,5,4,6]
# print(quick_sort(arr))


# def merge_sort(arr):
#     n = len(arr)
#     if len(arr) <=1:
#         return arr
#     mid = n//2
#     left = merge_sort(arr[:mid])
#     right = merge_sort(arr[mid:])
#     return merge(left,right)
# def merge(left,right):
#     result = []
#     i = j =0
#     while i < len(left) and j < len(right):
#         if left[i] <= right[j]:
#             result.append(left[i])
#             i+=1
#         else:
#             result.append(right[j])
#             j+=1
#     result.extend(left[i:])
#     result.extend(right[j:])
#     return result


# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         for j in range(0,n-1-i):
#             if arr[j] > arr[j+1]:
#                 arr[j] , arr[j+1] = arr[j+1], arr[j]
#     return arr
# arr = [7,1,3,2,5,4,6]
# print(bubble_sort(arr))


# def selection_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         minimum_index = i
#         for j in range(i+1,n):
#             if arr[j] < arr[minimum_index]:
#                 minimum_index = j
#         arr[i] , arr[minimum_index] = arr[minimum_index] , arr[i]
                
#     return arr
# arr = [7,1,3,2,5,4,6]
# print(selection_sort(arr)) 

# def insertion_sort(arr):
#     n = len(arr)
#     for i in range(1,n):
#         key = arr[i]
#         j = i-1
#         while j>=0 and key < arr[j]:
#             arr[j+1] , arr[j] = arr[j] , arr[j+1]
#             j-=1
#     return arr
# arr = [7,1,3,2,5,4,6]
# print(insertion_sort(arr))

# def merge_sort(arr):
#     if len(arr) <=1:
#         return arr
#     mid = len(arr)//2
#     left = merge_sort(arr[:mid])
#     right = merge_sort(arr[mid:])
#     return merge(left,right)
# def merge(left,right):
#     i = j =0
#     result = []
#     while i< len(left) and j< len(right):
#         if left[i] <= right[j]:
#             result.append(left[i])
#             i+=1
#         else:
#             result.append(right[j])
#             j+=1
#     result.extend(left[i:])
#     result.extend(right[j:])
#     return result
# arr = [7,5,6,3,4,1,2]
# print(merge_sort(arr))



# def quick_sort(arr):
#     if len(arr) <=1:
#         return arr
#     pivot = arr[len(arr)//2]
#     mid = []
#     left = []
#     right = []
#     for x in arr:
#         if x < pivot:
#             left.append(x)
#         elif x==pivot:
#             mid.append(x)
#         else:
#             right.append(x)
#     return quick_sort(left) +mid + quick_sort(right)
# arr = [7,5,6,3,4,1,2]
# print(quick_sort(arr))
    
