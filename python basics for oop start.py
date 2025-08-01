###########################################################
print('function')
###########################################################
# a function can perform a task like printing a sentence like below

def f():
    print('shirafkan')

f() 

# a function can return something

def g():
    return 'shirafkan'

# when a function returns something, we usually should apply print function to depict the results or use its output in another function

print(g())

# A fuction can receive an input and perform an action based on it.

def h(p):
    print(p)

h('shirafkan')    

print('------')

# A function can have multiple returns

def f(x,y):
    if x > y :
        return x
    return y

# we can use previously defined function inside other functions

def g(x,y,z):
    return f(x , f(y,z))

print(g(3,8,2))  # 8

print('-------------')

# For adoption of a variable out of a fucntion with the same name of a variable in a function, we specify global term inside of a function.

x = 7
def func():
    global x
    print(x)   # 7
    x = 3
    print(x)   # 3

func()    
print(x)       # 3

print('-------------')

# A function can have more than one output

def f(a, b):
    a *= 2
    b += 3
    return a, b

x = 4
y = 6
m, n = f(x, y)
print(m)        # 8
print(n)        # 9

print('-------------')

# The input a function can be a list

def f(lst):
    lst[0] *= 2
    lst[1] /= 3

a = [4, 9] 
f(a)  
print(a[0])    # 8
print(a[1])    # 3.0

print('-------------')

# The input a function can be a dictionary
def h(my_dict):
    my_dict['x'] *= 2
    my_dict['y'] /= 3

d = {'x':4  , 'y':9}    
h(d)
print(d['x'])    # 8
print(d['y'])    # 3.0

print('-------------')

def test(x, y):
    print(x, y)

test(5, 2)           # 5 2
test(x = 5 , y = 2)  # 5 2
test(y = 2 , x = 5)  # 5 2
test(5 , y = 2)      # 5 2

print('-------------')

# keyword only argument. When we put an * in the function as an argument, after that every variables must be specified by its name

def f(*, x=8):
    print(x)

f()        # 8
f(x = 2)   # 2
# f(3)     #  f() takes 0 positional arguments but 1 was given

print('-------------')

# var arguments. When we put an * before a variable, it can take one or more inputs

def add_more(a, b, *c):
    """
    Adds two required arguments and any number of additional arguments.

    Args:
        a: The first required argument.
        b: The second required argument.
        *c: Additional arguments which will be summed up.

    Returns:
        None. Prints the sum of all provided arguments.
    """
    print(a + b + sum(c))

add_more(5, 2, 7 , 8 , 12)   # 5+2+7+8+12=  
add_more(2, 6)               # 8

print('-------------')


def f(*x , y='.'):
    return y.join(x)

print(f('ali', 'reza'))                     # ali.reza
print(f('ali', 'reza', 'sara', y='/'))      # ali/reza/sara

print('-------------')


# In this case, we can enter the variable a and any nubmer of inputs, but if we want to enter b and c, it is required to specify other by their names
def test(a, *, b=7, c=9):
    print(a, b, c)


test(5)  # 5  7  9
test(1, b=4)  # 1  4  9

# test(1, b=2, 6)    #  positional argument follows keyword argument

# test(1, 3, c=4)

print('-------------')

# Including a dictionary as an input in a function

def f(a, b , *c , **d):
    print(a)  # 3
    print(b)  # 4
    print(c)  # (7, 1, 6)
    print(d)  # {'x': 5, 'y': 7, 'z': 9}

f(3, 4, 7, 1, 6, x=5, y=7, z=9)    


print('-------------')

def count_char(s):
    """
    Count the occurrences of each character in a string.

    Args:
        s: A string whose characters are to be counted.

    Returns:
        A dictionary with characters as keys and their counts as values.
    """
    d = {}
    for i in s:
        if i in d.keys():
            d[i] +=1
        else:
            d[i] = 1
    return d

print(count_char('abbcfab'))       # {'a': 2, 'b': 3, 'c': 1, 'f': 1}  


print('-------------')

'''
switch(a){
   case 1: return 'one' ;break;
   case 2: return 'two' ;break;
   defualt :return 'nothing';
}
'''

def switch(a):
    d = {1:'one' , 2 : 'two'}
    return d.get(a,'nothing')

print(switch(1))  # one
print(switch(2))  # two
print(switch(3))  # nothing

print('-------------')
a = [1, 2, 3, 1, 4, 2]

# New defiend match.. case structure in python 3.10+
def matching(a):
    match a:
        case 1:
            return "one"
        case 2:
            return "two"
        case _:
            return "nothing"
        
print(matching(1))                 # one
print(matching(2))                 # two
print(matching(3))                 # nothing

print('--- PEP 484 --------')

def greeting(name: str) -> str:
    return 'Hello ' + name

print(greeting('farshid'))         # Hello farshid

print('-----------')

def add(x:int, y:int) -> int:
    '''
     sum two number
    '''
    print(x+y)

add(2, 3)  # 5

print(add.__annotations__)
# {'x': <class 'int'>, 'y': <class 'int'>, 'return': <class 'int'>}

print(add.__doc__)   # sum two number


###############################################################
print('recursive')
##############################################################
'''
iterative:
            n! = 1*2*3*...*n
            
recursive:
            n! = n * (n-1)!
            1! = 1

4! = 4 * 3! = 4 * 6 = 24
3! = 3 * 2! = 3 * 2 = 6
2! = 2 * 1! = 2 * 1 = 2
1! = 1

'''

def fact(n):
    if n == 1:
        return 1
    else:
        return n * fact(n-1)

print(fact(4))     # 24

print('---------------')


###############################################################
print('lambda')
##############################################################

add = lambda x, y : x * y 
print(add(2, 3))   # 6

print('-------------')

f = lambda x, y : (x + y , x - y)
print(f(8, 1))                     # (9, 7)

print('---map---')

lst = ['ALI', 'REZA'] 
print(list(map(str.lower, lst)))     #['ali', 'reza']

print('-------------')

a = ['mahsa', 'sara']
b = [20, 16]

print(list(zip(a,b)))                # [('mahsa', 20), ('sara', 16)]

print(list(map(lambda x, y : (x,y) , a , b))) 

print('-------------')

a = [1, 3]
b = [2, 4]
print(list(map(lambda x, y :x+y, a, b)))   # [3, 7]

print('-------------')

a = [16, 7, 14, 6]
print(list(map(lambda x : x < 10 , a)))    # [False, True, False, True]

print('--- filter ---')

a = [16, 7, 14, 6]
print(list(filter(lambda x : x < 10 , a)))  # [7, 6]

print('-------------')

a = [12, 17, '', 6,'' , 18]
print(list(filter(None,a)))       # [12, 17, 6, 18]

print('--- reduce ---')

from functools import reduce

lis = [12, 17, 6, 18]
add = lambda a,b : a+b

print(reduce(add, lis))        # 53   : (((12+17)+6)+18)


print('----- sorted --------')

lst = [12, 17, 6, 18]
print(sorted(lst))             # [6, 12, 17, 18]

print('-------------')

d = {'ali' : 12, 'sara' : 17, 'taha' : 6 , 'mahsa' : 18}
print(sorted(d.items() , key = lambda x : x[1]))

# [('taha', 6), ('ali', 12), ('sara', 17), ('mahsa', 18)]
