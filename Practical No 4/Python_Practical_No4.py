#List in python
l=[1,1,1,2,3,4,5,6]
print(l)

#Slicing
print(l[0:4])
print(l[:])
print(l[:2])
print(l[2:])
#indexing
print(l[0])
#List methods
l.append(7)
print(l)
l.insert(0,10)
print(l)

l.sort()
print(l)

l.extend([20,30,40,100])
print(l)
print(l.pop())
print(l.pop(5))
l.remove(5)
print(l)
print(len(l))
print(l.count(1))


l.sort(reverse=True)
print(l)

print(l.index(40))

l.reverse()
print(l)

l1=l.copy()
print(l1)
