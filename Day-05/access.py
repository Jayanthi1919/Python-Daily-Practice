s1 = 'hello'
s2 = 'world'
print(s1,s2)
print(s1[2])
for i in s1:
    print(i)
print(id(s1[2]))
print(id(s1[3]))
print(s1[4],id(s1[4]))
print(s2[1],id(s2[1]))
print(s1[4] is s2[1])

