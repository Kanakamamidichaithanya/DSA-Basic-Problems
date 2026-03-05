# n = int(input("enter the number of prime number syou want"))
# prime_count= 0
# num = 2
# while prime_count<n:
#     for i in range(2, int(num**0.5)+1):
#         if num % i == 0:
#             break
#     else:
#         print(num, end =" ")
#         prime_count +=1
#     num+=1


# even = [i for i in range(10) if i%2 == 0]
# print(even)

# def password_strength_checker(password):
#     rating = 5  # Start with 4 points
    
#     # Check length
#     if len(password) < 8:
#         rating -= 1
    
#     # Check uppercase letters
#     if not any(char.isupper() for char in password):
#         rating -= 1
    
#     # Check lowercase letters
#     if not any(char.islower() for char in password):
#         rating -= 1
    
#     # Check special characters
#     if not any(char in "!@#$%&*()+_-=" for char in password):
#         rating -= 1
    
#     # Return strength rating
#     return rating

# # Example usage
# password = "abc123!"
# strength = password_strength_checker(password)
# print(f"Password strength rating: {strength}/4")



# n = "pop"
# rev = n[::-1]
# print(rev)

# numbers = [1,2,3,4,5]
# squares = list(map(lambda x: x**2, numbers))
# print(squares)

# numbers = [1, 2, 3, 4, 5]
# squares = list(map(lambda x: x**2, numbers))
# print(squares)

# numbers = []
# for i in range(1,101):
#     numbers.append(i)
# divisors = list(range(1,101))
# prime_numbers = []
# prime = list(map(lambda x,y: x%y!=0,numbers,divisors))
# prime_numbers.append(prime)
# print(prime_numbers)

# number = list(map(str("enter an number")))
# print(number)

# def prime_count(n):
#     count = 0
#     num = 2
#     totalcount = []
#     while count<n:
#         for i in range(2, int(num ** 0.5) +1):
#             if num%i == 0:
#                 break
#         else:
#                 print(num, end=" ")
#                 totalcount.append(num)
#                 count+=1
#         num += 1
#     print(len(totalcount), end = " ")

# def is_prime(num):
#     if num <= 1:
#         return False
#     for i in range(2, int(num**0.5) + 1):
#         if num % i == 0:
#             return False
#     return True
# print(is_prime(23))


# lst = [1,2,3,4,5,6,7,8,9,10]
# greater_than_five = list(filter(lambda x:x>5,lst))
# print(greater_than_five)


# class dog():
#     def sound():
#         print("braking")
# dog.sound()



# class Bankaccont:
#     def __init__(self,owner,balance):
#         self.owner = owner
#         self.balance = balance
#     def details(self):
#         print(f"hi! {self.owner}, you have{self.balance}")
#     def deposit(self,amount):
#         selfbalance+=amount
#     def withdraw(self,amount):
#         if self.balance < amount:
#             print("your balance is low")
#         else:
#             self.balance -= amount
#             return self.balance

# account = Bankaccont("chaithanya",5000)
# account.withdraw(2000)
# print(account.details())


# class Person():
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def display(self):
#         print(f"name is {self.name} and age is {self.age}")
    
# class Student(Person):
#     def __init__(self,name,age,grade):
#         Person.__init__(self,name,age)
#         self.grade = grade
#     def display(self):
#         print(f"name is {self.name}, age is {self.age} and grade is {self.grade}")

# class Athlete(Student,Person):
#     def __init__(self,name,age,grade,sports):
#         super().__init__(name,age,grade)
#         self.sports = sports
#     def display(self):
#         super().display()
#         print(f"and he plays {self.sports}")

# def details_display(student):
#     print(Person.display())

# a1 = Athlete("chaithu",20,"A","cricket")
# a1.details_display()



# from abc import ABC,abstractmethod

# ## Define an abstract class
# class Vehicle(ABC):
#     @abstractmethod
#     def start_engine(self):
#         pass

# ## Derived class 1
# class Car(Vehicle):
#     def start_engine(self):
#         return "Car enginer started"
    
# ## Derived class 2
# class Motorcycle(Vehicle):
#     def start_engine(self):
#         return "Motorcycle enginer started"
    

# def engine_started(vehicle):
#     print(vehicle.start_engine())

# car = Car()
# motorcycle = Motorcycle()

# engine_started(car)


# from abc import ABC, abstractmethod


# class Payment(ABC):
#     @abstractmethod
#     def pay(self, amount):
#         pass

# class CreditCardPayment(Payment):
#     def pay(self, amount):
#         print(f"Paid {amount} using Credit Card")

# class PayPalPayment(Payment):
#     def pay(self, amount):
#         print(f"Paid {amount} using PayPal")

# class UPIPayment(Payment):
#     def pay(self, amount):
#         print(f"Paid {amount} using UPI")

# def process_payment(payment, amount):
#     payment.pay(amount)

# credit = CreditCardPayment()
# paypal = PayPalPayment()
# upi = UPIPayment()

# # Process payments using same function
# process_payment(credit, 500)    # Paid 500 using Credit Card
# process_payment(paypal, 1000)   # Paid 1000 using PayPal
# process_payment(upi, 250)       # Paid 250 using UPI


# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.__marks = marks
#     def get_marks(self):
#         return self.__marks
#     def update_marks(self,marks):
#         if marks > 100 and marks <100:
#             self.__marks = marks
#         else:
#             print("inavlid marks")
# s1 = Student("chaithu",11)
# # print(s1.get_marks())
# s1.update_marks(-5)
# print(s1.get_marks())

# from abc import ABC , abstractmethod
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
# class Circle(Shape):
#     def area(self,radius):
#         return 3.14* radius**2
# class Rectangle(Shape):
#     def area(self,lenght,breadth):
#         return 


# def factorial(number):
#     fact = 1
#     for i in range(1,number +1):
#         fact = fact*i
#     return fact
# print(factorial(5))


# n = int(input("enter a number to check:"))
# arm = 0
# temp = n
# power = len((n))
# while temp>0:
#     rem = temp%10
#     arm = arm + rem**power
#     temp = temp//10
# if arm == n:
#     print("is a armstrong")
    

# n = int(input("enter a number"))
# rev = 0
# temp = n
# while temp>0:
#     rem = temp %10
#     rev = rev *10 + rem
#     temp = temp //10
# print(rev)

# n = 10
# for i in range (2, int(n ** 0.5) +1):
#     if n % i == 0:
#         print("not a prime")
#         break
#     else:
#         print("is a prime")


# n = 5
# a = 0
# b = 1
# while n > 0:
#     print(a)
#     c = a+b
#     a = b
#     b = c 
#     n =n -1



# n = int(input("enter number of prime number:"))
# prime_count = 0
# num = 2
# while prime_count < n:
#     for i in range (2,int(num **0.5)+1):
#         if num % i == 0:
#             break
#     else:
#         print(num, end =" ")
#         prime_count +=1
#     num +=1

# n = int(input("enter the number of prime number syou want"))
# prime_count= 0
# num = 2
# while prime_count<n:
#     for i in range(2, int(num**0.5)+1):
#         if num % i == 0:
#             break
#     else:
#         print(num, end =" ")
#         prime_count +=1
#     num+=1




# n = int(input("enter:"))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print("*", end = " ")
#     print()



# def binary_search(arr,target):
#     start = 0
#     end = len(arr) - 1
#     while start <= end:
#         mid = (start + end)//2
#         if arr[mid] == target:
#             return mid
#         elif arr[mid] > target:
#             end = mid -1
#         elif(arr[mid]< target):
#             start = mid +1
#     return -1
# arr1 = [1,2,3,4,6,7]
# target1 = 6
# print(binary_search(arr1,target1))
   


# def linear_search(arr, target):
#     for i in range(0, len(arr)):
#         if arr[i] == target:
#             print("found")
#             return
#     print("invalid number")
# arr1 = [1,2,3,4,5,6]
# target1 = 5
# linear_search(arr1, target1)

# def binary_search(arr, target):
#     start = 0
#     end = len(arr)-1
#     while start <=end:
#         mid = (start+end)//2
#         if arr[mid] == target:
#             return mid
#         elif(arr[mid] > target):
#             end = mid -1
#         elif(arr[mid] < target):
#             start = mid + 1

#     return -1
# roll_numbers = [101, 105, 110, 120, 125, 130, 140, 150, 160]
# print(binary_search(roll_numbers,125))



# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         for j in range(0,n-1-i):
#             if arr[j] > arr[j+1]:
#                 arr[j],arr[j+1] = arr[j+1], arr[j]
#     return arr
# chaithu = [21,10,19,14,23,20]
# print(bubble_sort(chaithu))

# scores = [45, 12, 89, 33, 72, 56, 9, 100]
# n = len(scores)
# for i in range(0,n-1):
#     for j in range(0,n-1-i):
#         if scores[j] > scores[j+1]:
#             scores[j],scores[j+1] = scores[j+1],scores[j]
#     print(f"after pass:",{i+1},[scores])
# print("the sorted scores are:",[scores])



# def selection_sort(lst):
#     n = len(lst)
#     for i in range(0,n-1):
#         min_index = i
#         for j in range(i+1,n):
#             if lst[j] < lst[min_index]:
#                 min_index = j
#         lst[i], lst[min_index] = lst[min_index], lst[i]
#         print(f"after pass {i+1} : {lst}")
#     return lst

# marks = [78, 45, 89, 32, 90, 55, 68]
# print(selection_sort(marks))




# def bubble_sort(lst):
#     num = len(lst)
#     for i in range(0,num-1):
#         smallest = i
#         for j in range (i+1, num):
            
#             if lst[j] < lst[smallest]:
#                 smallest = j
#             lst [i] , lst[smallest] = lst[smallest] ,lst [i]
#             print(f"after pass {i+1} : {lst}")
#     return lst

# lst = [7, 3, 9, 1, 5, 2]
# print(bubble_sort(lst))
        

# def insertion_sort(lst):
#     n = len(lst)
#     for i in range(1,n):
#         key = lst[i]
#         j = i-1
#         while j >= 0 and lst[j] > key:
#             lst[j+1] = lst[j]
#             j = j-1
#         lst[j+1] = key
#     return lst

# lst = [2,4,1,6,3,9]
# print(insertion_sort(lst))


# from abc import ABC,abstractmethod

## Define an abstract class
# class Vehicle():
#     # @abstractmethod
#     def start_engine(self):
#         pass

# ## Derived class 1
# class Car(Vehicle):
#     def start_engine(self):
#         return "Car enginer started"
    
# ## Derived class 2
# class Motorcycle(Vehicle):
#     def start_engine(self):
#         return "Motorcycle enginer started"
    
# # Function that demonstrates polymorphism
# def start_vehicle(vehicle):
#     print(vehicle.start_engine())

# ## create objects of cAr and Motorcycle

# car = Car()
# motorcycle = Motorcycle()

# start_vehicle(car)



# class Student_marks:
#     def __init__(self,marks):
#         self.__marks = marks

#     def getmarks(self):
#         print(f"the marks is {self.__marks}")

#     def setmarks(self,marks):
#         if self.__marks > 100:
#             print("invalid marks")
#         else:
#             self.__marks += marks
#             print(f"{self.__marks}")
    
# marks = Student_marks(30)
# print(marks.setmarks(20))




# def bubble_sort(lst):
#     n = len(lst)
#     for i in range(0,n-1):
#         for j in range(0,n-1-i):
#             if lst[j] > lst[j+1]:
#                 lst[j] , lst[j+1] =  lst[j+1],lst[j] 
#     return lst

# lst = [12,5,1,3,10]
# print(bubble_sort(lst))


# def selection_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         minimum_index = i
#         for j in range(i+1,n):
#             if arr[j] < arr[minimum_index]:
#                 minimum_index = j
#         arr[i], arr[minimum_index] = arr[minimum_index], arr[i]
#     return arr
# arr = [4,2,3,1]
# print(selection_sort(arr))




# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(0,n-1):
#         for j in range(0,n-1-i):
#             if arr[j] > arr[j+1]:
#                 arr[j] , arr[j+1] = arr[j+1] , arr[j]
#     return arr
# arr1 = [2,1,5,3,7,6]
# print(bubble_sort(arr1))


# def selection_sort(arr):
#     n = len(arr)
#     for i in range(0,n):
#         minimum_index = i
#         for j in range(i+1,n):
#             if arr[j] < arr[minimum_index]:
#                 minimum_index = j
#         arr[i], arr[minimum_index] = arr[minimum_index], arr[i]
                
#     return arr
# arr = [4,2,3,1]
# print(selection_sort(arr))



# def insertion_sort(lst):
#     n = len(lst)
#     for i in range(1,n):
#         key = lst[i]
#         j = i-1
#         while j >= 0 and lst[j] > key:
#             lst[j+1] = lst[j]
#             j = j-1
#         lst[j+1] = key
#     return lst
# lst = [2,4,1,6,3,9]
# print(insertion_sort(lst))




# def insertion_sort(arr):
#     n = len(arr)
#     for i in range(1,n):
#         key = i
#         j = i-1
#         while j>=0 and arr[j] > key:
#             arr[j+1] = arr[j]
#             j = j-1
#         arr[j+1] = key
#     return arr
# arr = [9,4,6,3,7,1]
# print(insertion_sort(arr))


# def max_perimeter(arr):
#     n = len(arr)
#     arr.sort()
#     for i in range(n-1,1,-1):
#         a = arr[i-2]
#         b = arr[i-1]
#         c = arr[i]
#         if a+b > c:
#             return a+b+c
        
#     return -1
         
# arr = [6, 1, 6, 5, 8, 4]
# print(max_perimeter(arr))

# def maximize_sum(arr,k):
#     n = len(arr)
#     for i in range(k):
#         minimum_index = i
#         for j in range(i+1,n):
#             if arr[j] < arr[minimum_index]:
#                 minimum_index = j
#         arr[minimum_index] = -arr[minimum_index]
#     return sum(arr)
# arr = [-2, 0, 5, -1, 2]
# k = 4
# print(maximize_sum(arr,k))


# def insertion_sort(arr):
#     n = len(arr)
#     for i in range(1,n):
#         key = arr[i]
#         j = i-1
#         while j>=0 and arr[j] > key:
#             arr[j+1] = arr[j]
#             j = j-1
#         arr[j+1] = key
#     return arr
# arr = [4,3,7,1,9]
# print(insertion_sort(arr))


# def maximum_sum(arr,k):
#     n = len(arr)
#     for i in range(1,n):
#         key = arr[i]
#         j = i-1
#         while j>=0 and arr[j] > key:
#             arr[j+1] = arr[j]
#             j = j-1
#         arr[j+1] = key
    
# arr = [-2, 0, 5, -1, 2]
# print(maximum_sum(arr)



# def maximum_sum(arr,k):
#     n = len(arr)
#     for i in range(0,k):
#         min_index = 0
#         for j in range(1,n):
#             if arr[j] < arr[min_index]:
#                 min_index = j
#         arr[min_index] = -arr[min_index]
#         print(arr)
#     return sum(arr)
    
# arr = [-2, 0, 5, -1, 2]
# k =4
# print(maximum_sum(arr,k))


# def absolute_diff(arr):
#     n = len(arr)
#     arr.sort()
#     sum = 0
#     sum += arr[1] - arr[0]
#     sum += arr[n-1] - arr[n-2]
#     for i in range(1,n-1):
#         left_diff = arr[i] - arr[i-1] 
#         right_diff = arr[i+1] - arr[i]
#         sum += min(left_diff, right_diff)
#     return sum
# arr = [4, 1, 5]
# print(absolute_diff(arr))



# def wave(arr):
#     n = len(arr)
#     for i in range(0,n-1,2):
#         if i % 2 == 0:
#             arr[i], arr[i+1] = arr[i+1], arr[i]
#     return arr
# arr = [1,2,3,4,5]
# print(wave(arr))


# def wave(arr):
#     n = len(arr)
#     min_index = 0
#     for i in range(1,n):
#         key = arr[i]
#         j = i-1
#         while j>=0 and arr[j] > key:
#             arr[j+1] = arr[j]
#             j = j-1
#         arr[j+1] = key

#     for j in range(0,n-1,2):
#         if j % 2 == 0:
#             arr[j], arr[j+1] = arr[j+1], arr[j]
            
#     return arr
# arr = [5,1,4,2,3]
# print(wave(arr))

# def minimum(arr):
#     n = len(arr)
#     sum = 0
#     for i in range(0,n):
#         minimum = i
#         key = arr[i]
#         j = i-1
#         while j >= 0 and arr[j]>key:
#             minimum = j
#             arr[j+1] = arr[j]
#             j= j-1
#         arr[j+1] = key 
    
        
# arr = [7, 3, 2, 4, 9, 12, 56]
# print(minimum(arr))


# def absolute_diff(arr):
#     n = len(arr)
#     for i in range(1,n):
#         min_index = 0
#         key = arr[i]
#         j = i-1
#         while j>=0 and arr[j] > key:
#             arr[j+1] = arr[j]
#             j = j-1
#         arr[j+1] = key
#     for j in range(0,n):
#         for k in range(j+1,n):
#             if arr[k] - arr[j] == 78:
#                 print(f"the two values are:{arr[k],arr[j]}")
#         return (arr[j], arr[k])
# arr = [5, 20, 3, 2, 50, 80]
# print(absolute_diff(arr))


# def hasTripletSum(arr,x):
#     n = len(arr)
#     for i in range(0,n-2):
#         st = set()
#         for j in range(i+1,n):
#             second_number = x - arr[i] - arr[j]
#             if second_number in st:
#                 return True
#             st.add(arr[j])
#     return False
# arr = [1, 4, 45, 6, 10, 8]
# print(hasTripletSum(arr,x=13))
# if hasTripletSum(arr, x=13):
#     print("true")
# else:
#     print("false")

# def closest3Sum(arr, target):
#     n = len(arr)
#     minDiff = float('inf')
#     res = 0
#     num_set=[]

#     # Generating all possible triplets
#     for i in range(n - 2):
#         for j in range(i + 1, n - 1):
#             for k in range(j + 1, n):
#                 currSum = arr[i] + arr[j] + arr[k]
#                 currDiff = abs(currSum - target)
#                 num_set.append[currDiff]
#     return currDiff.min()
# arr = [-1, 2, 2, 4]
# target = 4
# print(closest3Sum(arr, target))

# from collections import Counter
# def topkfreq(arr,k):
#     mp = Counter(arr)
#     freq = list(mp.items())
#     freq.sort(key = lambda x:(x[1], x[0]),reverse=True)
#     result = []
#     for i in range(k):
#         result.append(freq[i][0])
#     return result
# arr = [3, 1, 4, 4, 5, 2, 6, 1]
# print(topkfreq(arr,3))


# def frequency(arr,x):
#     freq_num = {}
#     for i in range(0,len(arr)):
#         if arr[i] in freq_num:
#             freq_num[arr[i]]+=1
#         else:
#             freq_num[arr[i]] = 1
#         sorte = dict(sorted(freq_num.items(),key = lambda x: x[1],reverse = True))
#     return sorte
# arr = [3, 1, 4, 4, 5, 2, 6, 1]
# print(frequency(arr,3))


# n = [2,1,4,1,44,5,7,6,0,8,5]
# m = [3,2,6,4,7,4,8,4,3,1,8]
# hash_list = {}
# for x in n:
#     if x in hash_list:
#         hash_list[x] += 1
#     else:
#         hash_list[x] = 1
# result = {}
# for y in m:
#     if y in hash_list:
#         result[y] = hash_list[y]
#     else:
#         result[y] = 0
# print(hash_list)
# print(result)

# arr1 = [1,2,3,4,5,6,7,8,9,1,2,3,4,5,6,7]
# freq = {}
# for x in arr1:
#     if x in freq:
#         freq[x]+=1
#     else:
#         freq[x] = 1
# for x in arr1: 
#     freq[x] = freq.get(x, 0) + 1


# arr1 = [1,2,3,4,5,6,7,8,9,1,2,3,4,5,6,7]
# freq = {}
# for x in arr1:
#     freq[x] = freq.get(x, 0) +1 
# no_repeat = list(filter(lambda item: item[1] == 1, freq.items()))
# print(no_repeat)


# def anagrams(str1,str2):
#     freq = {}
#     for x in str1:
#         freq[x] = freq.get(x,0)+1
#     for y in str2:
#         if y not in freq:
#             return "not an anagram"
#         freq[y] -=1
#         if freq[y]<0:
#             return "is not anagram"
#     return "is an anagram"
# str1 = "listen"
# str2 = "silent"
# print(anagrams(str1,str2))
            


# def greet():
#     count = 0
#     if count == 4:
#         return
#         print("chaithanya")
#         count +=1
# greet()


# def sorting_array(arr):
#     n = len(arr)
#     for i in range(1,n):
#         if arr[i-1] > arr[i]:
#             arr[i-1],arr[i] == arr[i],arr[i-1]
#     return arr
# arr = [2,1,4,3,6,5,8]
# print(sorting_array(arr))

# def permute(s, ans=""):
#     if len(s) == 0:
#         print(ans)
#         return
    
#     for i in range(len(s)):
#         ch = s[i]
#         left = s[:i]
#         right = s[i+1:]
#         permute(left + right, ans + ch)

# permute("ABC")



# def permute(s, ans = ""):
#     if len(s) == 0:
#         print(ans)
#         return
#     for i in range(len(s)):
#         ch = s[i]
#         left = s[:i]
#         right = s[i+1:]
#         permute(left+right,ans+ch)
# s = "abc"
# permute(s)

