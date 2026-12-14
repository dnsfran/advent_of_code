from abc import ABC, abstractmethod
from fractions import Fraction
# file_name = "./day7_part1_test.txt"
file_name = "./day7_part1.txt"

expr = {}


class Operator(ABC):
    def __init__(self, name):
        self.name = name

    def __hash__(self):
        pass

    def nodes(self):
        pass

    def del_op(self):
        for node in self.nodes():
            expr[node] = expr[node] - {self}
    
class Between(Operator):

    def __init__(self, middle, left, right):
        super().__init__("between")
        if left < right:
            right,left = left, right
        self.left = left
        self.right = right
        self.middle = middle

    def __eq__(self, other): 
        return self.middle == other.middle and self.left == other.left and self.right == other.right

    def __hash__(self):
        return hash((self.left, self.right, self.middle))

    def nodes(self):
        return set((self.left,self.right,self.middle))

class From(Operator):

    def __init__(self, begin, end, offset):
        super().__init__("from")
        self.begin = begin
        self.end = end
        self.offset = offset

    def __eq__(self, other): 
        return (self.begin == other.begin and self.end == other.end) or (self.end == other.begin and self.begin == other.end)

    def __hash__(self):
        return hash(frozenset((self.begin, self.end)))

    def nodes(self):
        return set((self.begin,self.end))

class At(Operator):

    def __init__(self, pt_name, cx, cy):
        super().__init__("at")
        self.pt_name = pt_name
        self.cx = cx
        self.cy = cy

    def __eq__(self, other):
        return self.pt_name == other.pt_name

    def __hash__(self):
        return hash(self.pt_name)

    def nodes(self):
        return {self.pt_name}


def parse_line(line):
    word_list = line.split(" ")
    x = word_list[0]
    

    if "at" in word_list:
        # Exact position of this word
        # X = C
        pos = word_list[3].split(",")
        cx,cy = int(pos[0]),int(pos[1])
        # exp = ((x,"at",(cx,cy),(x)))
        exp = At(x,cx,cy)
        expr[x] = expr.get(x,set()) | {exp}

    elif "from" in word_list:
        # Exact position of this word
        # X = U + C
        # C = (dx, dy)
        pos = word_list[2].split(",")
        dx,dy = int(pos[0]),int(pos[1])
        u = word_list[-1]
        # exp = ((x,"from",u,(dx,dy),tuple(sorted([u,x]))))
        exp = From(u,x,(dx,dy))
        expr[x] = expr.get(x,set()) | {exp}
        expr[u] = expr.get(u,set()) | {exp}

    elif "between" in word_list:
        # 2*X = U + V
        u = word_list[3]
        v = word_list[5]
        # exp = ((x,"between",tuple(sorted([u,v])),tuple(sorted([u,v,x]))))
        exp = Between(x,u,v)
        expr[x] = expr.get(x,set()) | {exp}
        expr[u] = expr.get(u,set()) | {exp}
        expr[v] = expr.get(v,set()) | {exp}

    # coords[x] = 

with open(file_name) as f:
    for line in f:
        parse_line(line[:-1])


### Explore graph from X to destroy useless dependencies and remain only usefull var
usefull_nodes = set()
to_visit = {"X"}

# Catch all possible var that are usefull to find X
while to_visit:
    curr_node = to_visit.pop()
    usefull_nodes.add(curr_node)

    curr_exps = expr[curr_node]
    for exp in curr_exps:
        to_visit = to_visit | exp.nodes() - usefull_nodes

eliminated = -1

# Clear useless vars
while eliminated != 0:
    eliminated = 0
    for node in usefull_nodes:
        if len(expr[node]) < 2 and node != 'X':
            for op in expr[node]:
                op.del_op()
            usefull_nodes = usefull_nodes - {node}
            eliminated +=1


usefull_exp = set()
for node in usefull_nodes:
    usefull_exp |= expr[node]
# Gauss Jordan
indexes = {}
for idx, node in enumerate(usefull_nodes):
    indexes[node] = idx

# M V = C => V = M^-1 C
m = []

for exp in usefull_exp:
    line = [Fraction(0) for _ in usefull_nodes]
    
    if exp.name == "at":
        idx_pt = indexes[exp.pt_name]
        line[idx_pt] += 1
        line += [Fraction(exp.cx), Fraction(exp.cy)]
    
    elif exp.name == "between":
        idx_middle = indexes[exp.middle]
        idx_left = indexes[exp.left]
        idx_right = indexes[exp.right]
        line[idx_middle] += 2
        line[idx_left] += -1
        line[idx_right] += -1
        line += [Fraction(0),Fraction(0)]

    elif exp.name == "from":
        idx_begin = indexes[exp.begin]
        idx_end = indexes[exp.end]
        line[idx_begin] += -1
        line[idx_end] += 1
        line += [Fraction(exp.offset[0]), Fraction(exp.offset[1])]

    m.append(line)

n_col = len(m[0])
n_lin = len(m)
r = 0
for col in range(len(usefull_nodes)):
    if col % 50 == 0:
        print(col)
    for i in range(r,n_lin):
        if m[i][col]!= 0:
            m[r], m[i] = m[i], m[r]
            p = m[r][col]
            pivot_row = m[r]
            for j in range(n_col):
                if pivot_row[j] != 0:
                    pivot_row[j] = pivot_row[j] / p

            # Full of zeros
            nonzero = [j for j in range(n_col) if pivot_row[j] != 0]

            for k in range(n_lin):
                if k != r:
                    f = m[k][col]
                    if f == 0:
                        continue
                    row_k = m[k]
                    for j in nonzero:
                        row_k[j] -= f * pivot_row[j]

            r += 1
            break

n_vars = len(usefull_nodes)
ix = indexes["X"]
for row in m:
    others_zero = all(row[j] == 0 for j in range(n_vars) if j != ix)
    if row[ix] == 1 and others_zero:
        print(row[n_vars], row[n_vars + 1])
        break

