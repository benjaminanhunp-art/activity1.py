# list comprehension

list1 = [1,2,3,4,5]

list2 = []
for i in list1:
    list2.append(i*i)
print(list2)

list3 = [i*i for i in list1]
print(list3)

# map
def square(n):
    return n*n

list1 = [1,2,3,4,5]
result = map(square,list1)

print(list(result))


