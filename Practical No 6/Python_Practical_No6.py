#Dictionary in python

d={'Name':"ABC",
   'Roll_no':75,
   'Age':19,
   'Branch':'CSE',
   }
print(d)

#Methods
#1
print(d.keys())
#2
print(d.values())
#3
print(d.items())
#4
print(d.get('Name'))
#5
d.pop('Branch')
print(d)
#6
d.update({'Age':22})
print("UPDATE AGE:",d)
#7
d.popitem()
print("DELETE LAST KEY-VALUE PAIR:",d)
#8
d.setdefault('Branch','CSE')
print(d)
#9
new_dict=d.copy()
print(new_dict)
#10
d.clear()
print(d)


