t1 = (1, 2, 3, 4, 5)
t2 = (10, 20, 30, 20, 40)

print("Tuple t1:", t1)
print("Tuple t2:", t2)

print("First element:", t1[0])
print("Last element:", t1[-1])


print("Tuple Slicing")
print("t1[1:4]:", t1[1:4])
print("t1[:3]:", t1[:3])
print("t1[2:]:", t1[2:])
print("t1[::2]:", t1[::2])
print("t1[::-1]:", t1[::-1]) 


print("Tuple Operations")
#Length
print("Length of t1:", len(t1))
#Concatenation
concat = t1 + t2
print("Concatenation:", concat)
#Repetition
print("Repetition:", t1 * 2)
#Membership
print("Is 3 in t1?", 3 in t1)

print("Tuple Methods")
print("Count of 20 in t2:", t2.count(20))
print("Index of 30 in t2:", t2.index(30))

t1 = (1, 2, 3, 4, 5)
l=list(t1)
l.append(6)
t1=tuple(l)
print(t1)

t1 = (1, 2, 3, 4, 5)
l=list(t1)
l.insert(0,9)
t1=tuple(l)
print(t1)

t1 = (1, 2, 3, 4, 5)
l=list(t1)
l.extend([22,33,44])
t1=tuple(l)
print(t1)

t1 = (1, 2, 3, 4, 5)
l=list(t1)
l.remove(1)
t1=tuple(l)
print(t1)

t1 = (1, 2, 3, 4, 5)
l=list(t1)
l.pop()
t1=tuple(l)
print(t1)

t1 = (1, 2, 3, 4, 5)
l=list(t1)
l.reverse()
t1=tuple(l)
print(t1)


t = (1, 2, 3, 4)
print(t[0])
print(len(t))
