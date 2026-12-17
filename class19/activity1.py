list1 = [1,2,3,4]
# changable = mutable

list1[1]=1
print(list1)

tuple1 = (1,2,3,4)
# not changable = immutable

# tuple1[1] = 1
# print(tuple1)

print(len(list1))
print(len(tuple1))

abc = (1,2,3)
fge = (4,5,6)

ef = abc + fge
print(ef)

abc = (4,5,6,7,2,3,1)
print(abc[1:5])