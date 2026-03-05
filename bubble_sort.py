def bubble_sort(lst):
    n = len(lst)
    for i in range(0,n-1):
        for j in range(0,n-1-i):
            if lst[j] >  lst[j+1]:
                lst[j] , lst[j+1] =  lst[j+1],lst[j] 
    return lst

lst = [12,5,1,3,10]
print(bubble_sort(lst))


