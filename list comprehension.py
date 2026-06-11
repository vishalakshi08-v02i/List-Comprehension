#List comprehension
#a=["python","codegnan","course"]
#["PYTHON","CODEGNAN","COURSE"]
a=["python","codegnan","course"]
'''b=str(a)
print(b.upper())'''
'''for i in a:
    print(i.upper(),end=" ")'''
    
#syntax
#a=[exprt for var in collection/range]
'''a=["python","codegnan","course"]
b=[i.upper() for i in a]
print(b)'''

'''a=["vja","hyd","vzg"]
b=[i.title() for i in a]
print(b)'''

'''b=["PYTHON","JAVA","DSA"]
c=[i.lower() for i in b]
print(c)'''

'''a=[2,3,4,5,6,8,12,13]
b=[i**2 for i in a]
print(b)'''

#if usage in list comprehension
'''a=[i for i in range(16)]
print(a)'''

'''a=[i for i in range(21) if i%2==0]
print(a)'''

'''a=[i*i for i in range(21) if i%2==0]
print(a)'''

'''fruits=["apple","banana","grapes",
"kiwi","grapes","mango","berry"]
a=[i for i in fruits if "a" in i]
print(a)
a=[i for i in fruits if "a" not in i]
print(a)'''

'''a=[i*i if i%2==0 else i*5 for i in range(31)]
print(a)'''

'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i] + b[i] for i in range (5)]
print(c)'''






















