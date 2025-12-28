#Problem - 01 : Sum and Avg of List :-
# a = [1,2,3,4,5,6,7,8,9,10]
# sum = 0
# avg = 0

# for i in a:
#     sum += i
# print(sum)
# avg = sum/len(a)
# print(avg)

#Problem - 02 : Maximum element in List :-
# a = [1,2,3,4,5,6,7,8,9,10]
# print(max(a))   #max function , it tells maximum value / element inside a list.

# max = a[0]
# index = 0

# for i in range(len(a)):
#     if a[i] > max:
#         max = a[i]
#         index = i

# print(max)
# print(index)

#Problem - 03 : 2nd Maximum Number :
# a = [113,213,300,104,55,64,27,83,90,10]

# max = a[0]
# max2 = a[0]
# index = 0
# index2 = 0

# for i in range(len(a)):
#     if a[i] > max:
#         max2 = max
#         max = a[i]
#         index2 = index
#         index = i

# print(f"Max value is {max} and at index {index} , 2nd Max is {max2} and at index {index2}.")

# Problem - 04 : Check if list is Sorted: 

# a= [113,213,300,104,55,64,27,83,90,10]
# a= [11,12,14,16,18,20,22,24,36,78,90,99]

# for i in range(len(a)-1):
#     if a[i] < a[i+1]:
#         continue
#     else:
#         print("Your list is not sorted.")
#     break
# else:
#     print("Your list is sorted.")
# Swapping in Python:-
# a = 12
# b = 15

# a,b = b,a

# print(b)
# print(a)

# Problem - 05 : rotation in left by 1 and 1st element to end :

# a = [10,14,16,18,22,28,40,64,88,90]

# for i in range(len(a)-1):
#     a[i],a[i+1]  = a[i+1],a[i]

# print(a)

# Problem - 06 : rotation in Right by 1 :

# a = [10,14,16,18,22,28,40,64,88,90]

# for i in range(len(a)-1,0,-1):
#     a[i],a[i-1]  = a[i-1],a[i]

# print(a)

#Problem - 07 : left by k times:

# times = int(input("How many times: "))

# a = [10,14,16,18,22,28,40,64,88,90]
# for i in range(times):
#     for i in range(len(a)-1):
#         a[i],a[i+1]  = a[i+1],a[i]

# print(a)

#Problem - 08 : Right by k times:

# times = int(input("How many times: "))

# a = [10,14,16,18,22,28,40,64,88,90]
# for i in range(times):
#     for i in range(len(a)-1,0,-1):
#         a[i],a[i-1]  = a[i-1],a[i]

# print(a)

#Problem - 09 : Reverse entire list without swap element:

a = [10,20,30,40,50]
# b = [] #dont use b 

# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# print(b)

# method-2:

b = len(a)-1
for i in range(len(a)//2):
    a[i],a[b] = a[b],a[i]
    b = b-1
print(a)