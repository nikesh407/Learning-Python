# DATA TYPES IN VARIABLES - NSSD LTB
# 1.) Numbers : int, float, complex(2+3j)
# 2.) string : str - "nikesh"
# 3.) List : list - []
# 4.) Tuple : tuple -()
# 5.) boolean : bool - True/ False
# 6.) set : set {}
# 7.) dictionary : dict {}

# 1.) Numbers : int, float, complex(2+3j)
x = 5
print(x)
print(type(x))

x = 3.452
print(x)
print(type(x))


a = 2+3j
print(a)
print(type(a))

# 2.) string : str - "nikesh"
NAME = "NIKESH KHANNA"
print(NAME)

MyName = "nikesh khanna"
print(MyName)

name = '''nikesh khanna'''
print(name)
print(type(name))

# 3.) List : list - []

a = [11,12,13,14,15,'nikesh', True,5.67]
print(a)
print(type(a))

my_list = ['nikesh', 'khanna', 10.9, False, 789]
print(my_list)
print(type(my_list))

jiki = ['jiki', 'misu', 10.3, True, 637]
print(jiki)
print(type(jiki))

# 4.) Tuple : tuple -()
m = (11,12,13,14,15,'nikesh', True,5.67)
print(m)
print(type(m))

my_tuple = ('nikesh', 'khanna', 10.9, False,789)
print(my_tuple)
print(type(my_tuple))

my_tuple = ('nikesh', '1nna', 10.9, False,789)
print(my_tuple)
print(type(my_tuple))

# 5.) boolean : bool - True/ False

a = True
print(a)    

b= False
print(b)
print(type(b))

bool = 10>9
print(bool)

bool = 100<3
print(bool)
print(type(bool))

# 6.) set : set {}
my_set = {11,12,13,14,15,'nikesh', True,5.67}
print(my_set)
print(type(my_set))

set = {'nikesh', 'khanna', 10.9, False,789}
print(set)
print(type(set))

set1 = {'nikesh', 'khanna', 10.9, False,789}
print(set1)
print(type(set1))

# 7.) dictionary : dict {}   name is key and nikesh is value
dict = {'name': 'nikesh', 'age': 22, 'city': 'delhi'}
print(dict)
print(type(dict))

dict = {'name': 'nikesh', 'age': 22, 'city': 'delhi'}
print(dict)
print(type(dict))
print(dict.get('name'))


dict = {'name': 'nikesh', 'age': 22, 'city': 'delhi'}
print(dict)
print(dict.get('age'))
print(type(dict))