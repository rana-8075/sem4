s={10,20,30,40,50}
print(s)
s1={10,10,20,20,30,30,40,50}
print(s1)
s2={'rana',200,1.42,True}
print(s2)
(s2.add(12))
print(s2)
fs=frozenset(['e','f','g'])
print(fs)
s3=[]
print(s3)
s4={1,2,3,4,5,6}
for i in range(1,6,2):
    s4.add(i)
print(s4)
s5={1,2,3}
s6={5,6,7}
print(s5.union(s6))
print(s5.intersection(s6))
print(s5.difference(s6))
print(s5.symmetric_difference(s6))
print(s5.issubset(s6))
print(s5.issuperset(s6))
s7={1,2}
s7.add(3)
print(s7)
s7.update([4,5])
print(s7)







