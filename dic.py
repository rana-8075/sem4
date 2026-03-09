d1={1:'rana',2:'study',3:'computer science'}
print(d1)
d2=dict(a='my',b='name',c='is',d='rana')
print(d2)
#d3=dict(a='red',b='green',c='blue')
#print(d3['a'])
d2['e']='age 20'
print(d2)
d2= dict(a='apple',b='banana',c='orange',d='mango')
print(d2)
del d2['d']
print(d2)
#a=d2.pop()
k,v=d2.popitem()
print(k,v)
d2.clear()
print(d2)
d=dict(a='red',b='blue',c='green',d='pink',e='violet',f='black')
for k in d:
    print(k)
for v in d.values():
    print(v)
for k,v in d.items():
    print(f'{k}:{v}')
    print(f'key name: {k} and its value: {v}')
d4={1:'greek',2:'for',3:{'A':'Welcome','B':'To','C':'Geeks'}}
print(d4)
d5=d4.copy()
print(d5)
print(d5.get(2))
print(d5.get(4))
print(d5.items())
print(d5.keys())
print(d5.values())