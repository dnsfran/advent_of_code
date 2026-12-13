# file_name = "./day5_part1_test.txt"
file_name = "./day5_part1.txt"

def create_backspace():
    return lambda x : x//10

def create_to_oct():
    return lambda x : int(oct(x)[2:])

def create_div(a):
    return lambda x: x//a

def create_mul(a):
    return lambda x: x*a

def create_replace(a,b):
    return lambda y : int(''.join([x  if x != str(a) else str(b) for x in str(y)]))

def create_add(a):
    return lambda x : x * 10 + a

def read_op(op):
    op_str = op[1:-1]
    fct = lambda x : x

    if op_str == "oct":
        fct = create_to_oct()

    elif op_str == "bksp":
        fct = create_backspace()

    elif "->" in op_str:
        a,b = op_str.split("->")
        fct = create_replace(int(a), int(b))

    elif "*" in op_str:
        fct = create_mul(int(op_str[1:]))

    elif "/" in op_str:
        fct = create_div(int(op_str[1:]))

    else:
        fct = create_add(int(op_str))

    return fct


with open(file_name) as f:
    for line in f:
        list_ops = line.split(" ")
    available_functions = []
    for op in list_ops:
        available_functions.append(read_op(op))

to_visit = set([0])
visited = set()

while to_visit:
    x = to_visit.pop()
    visited.add(x)
    for fct in available_functions:
        a = fct(x)
        if a >= 10000:
            continue
        if a not in visited:
            to_visit.add(a)
        
res = 0
for x in visited:
    res+=x
print(res)
# replace_test = create_replace(5,4)
