import random
l=[random.randint(1,100) for i in range(10)]
print(l)
m=set(l)
m.add(84)
#m.remove(12)
m.discard(36)
print(m)
for i in m:
    print (i)
n=set()
print(n)
n={random.randint(1,87)for i in range(12)}
print(n)
print(m)
#set operations
#union
print(m|n)
print(m.union(n))
#intersection
print(m&n)
print(m.intersection(n))
#symetric difference = union-intersection
print(m^n)
print(m.symmetric_difference(n))
#difference
print(m-n)
print(m.difference(n))
print(n-m)
print(n.difference(m))