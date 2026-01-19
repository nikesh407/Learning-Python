# TypeCasting 
a= 1
print(type(a))    # int

b = "1"
print(type(b))

c = int(b)  # type casting from str to int
print(type(c))

print(c + a)   # 2

n = 12.5
m = int(n)  # type casting from float to int
print(m)
print(type(m))


in1 = 10
print(type(float(in1)))   # type casting from int to float


# implicit type casting
x = 5   # int
y = 2.5  # float                
z = x + y   # int + float = float
print(z)    
print(type(z))
# explicit type casting
p = 5.7
q = int(p)   # float to int
print(q)        
print(type(q))  
# another example
s = "123"           
t = int(s)  # str to int
print(t)    
print(type(t))  

a = bool(1)
b = bool(0)
print(a,b)
print(type(a), type(b))