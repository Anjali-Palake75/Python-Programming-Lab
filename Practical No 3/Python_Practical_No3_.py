#String Operations in python

s1="KIT Shelve Pandharpur"
s2="GCEKarad"
print(s1)
print(s2)

#String concatenation
print(s1+s2)

#String repetition
print(s1*2)

#String indexing
print(s1[2])
print(s2[4])

#String slicing
print(s1[0:3])
print(s1[11:22])


#String length
print(len(s1))
print(len(s2))

#Membership operation
print("KIT" in s1)
print("GCEKarad" in s2)
print("KPC" in s1)
print("KPC" not in s1)

#String comparison
print(s1==s2)
print(s1>s2)
print(s1<s2)
print(s1>=s2)
print(s1<=s2)
print(s1!=s2)

#String Functions
print("UPPER: "+s1.upper())
print("LOWER: "+s1.lower())
print(s1.replace("KIT","KPC"))
print(s1.find("Pandharpur"))

s=" ABC "
r=s.strip()
print(r)       #Removes spaces
res=s1.split()
print(res)
