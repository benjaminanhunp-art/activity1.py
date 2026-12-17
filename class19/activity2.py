tuple1 = (1,2,3,3,2,1)
size = int(len(tuple1)/2)

def if_palindrome():
    for i in range(1,size + 1):
        if tuple1[i-1] != tuple1[-i]:
            return False 
    return True

print(if_palindrome())
