# without map 
# l = [10,20,30,40,50,60,70,80,90]
# k =[]
# for i in l:
#     a = i*i
#     k.append(a)
# print(k)


# map and lambda
# l = [10,20,30,40,50,60,70,80,90]
# k = map(lambda a:a*a,l)
# print(list(k))


# l = ["python","java","php","android"]
# k = map(lambda a:len(a),l)
# print(list(k))



#filter

# l = [10,20,5,6,7,8,9,11,45,23,54,12]
# n = filter(lambda a: a%2!=0,l)
# print(list(n))


# subject = ["python", "java", "html", "css", "php"]
# # n = filter(lambda a: a.startswith("p"),subject)
# n = filter(lambda i : "a" in i, subject)
# print(list(n))


# perfect square root
# l = [4,5,8,9,16,24,25,33,66,81,144]
# k = filter(lambda a : (a**0.5)%1==0,l)
# print(list(k))

# or
# import math
# l = [4,5,8,9,16,24,25,33,66,81,144]
# k = filter(lambda a : math.sqrt(a).is_integer(),l)
# print(list(k))

# max 
from functools import reduce
l = [4,5,8,9,15,16,24,27,33,66,81,144]
# def max(a,b):
#     if a>b:
#         return a
#     else:
#         return b

# k = reduce(max,l)
# k = reduce(lambda a,b: a if a>b else b,l)
# print(k)

# min 
from functools import reduce
l = [4,5,8,9,15,16,24,27,33,66,81,144]
# def min(a,b):
#     if a>b:
#         return a
#     else:
#         return b

# k = reduce(min,l)
# k = reduce(lambda a,b: a if a<b else b,l)
# print(k)

# sum 
# from functools import reduce
# l = [4,5,8,9,15,16,24,27,33,66,81,144]
# def sum(a,b):
    
# k = reduce(lambda a,b: a+b,l)
# print(k)