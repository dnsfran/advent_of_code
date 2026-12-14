from abc import ABC, abstractmethod

# file_name = "./day7_part1_test.txt"
file_name = "./day7_part1.txt"

positions = {}
coords = {}

class Operator(ABC):

    @abstractmethod
    def find_location(self):
        # Returns the location of the point
        pass

    @abstractmethod
    def give_dependencies(self):
        # Returns dependencies of the operation
        pass


class Between(Operator):

    def __init__(self, name1, name2):
        self.name1 = name1
        self.name2 = name2

    def find_location(self):
        c1 = positions.get(self.name1,None)
        c2 = positions.get(self.name2,None)
        
        if c1 == None:
            coord = coords.get(self.name1,None)
            if coord == None:
                return (-1,-1)
            c1 = coord.give_location()
            positions[coord] = c1
        if c2 == None:
            coord = coords.get(self.name2,None)
            if coord == None:
                return (-1,-1)
            c2 = coord.give_location()
            positions[coord] = c2

        return ((c1[0]+c2[0])//2,((c1[1]+c2[1])//2))

    def give_dependencies(self):
        # Returns dependencies of the operation
        return [self.name1, self.name2]

class From(Operator):

    def __init__(self, name, offset):
        self.name = name
        self.offset = offset

    def find_location(self):
        c = positions.get(self.name,None)
        if c == None:
            coord = coords.get(self.name,None)
            if coord == None:
                return (-1,-1) 
            c = coord.give_location()
            positions[coord] = c
        return (c[0]+self.offset[0],c[1]+self.offset[1])

    def give_dependencies(self):
            # Returns dependencies of the operation
            return [self.name]

class At(Operator):

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def find_location(self):
        return (self.x,self.y)

    def give_dependencies(self):
        # Returns dependencies of the operation
        return []


class Coord:
    def __init__(self, op : Operator):
        self.operator = op

    def give_location(self):
        return self.operator.find_location()

    def add_operator(self, op):
        self.operator.append(op)

    def give_dependencies(self):
        dep = []
        for op in self.operator:
            dep += op.give_dependencies()
        return dep


def parse_line(line):
    word_list = line.split(" ")
    name = word_list[0]
    
    if "at" in word_list:
        # Exact position of this word
        pos = word_list[3].split(",")
        x,y = int(pos[0]),int(pos[1])
        op = At(x,y)

    elif "from" in word_list:
        # Offset from a point
        pos = word_list[2].split(",")
        dx,dy = int(pos[0]),int(pos[1])
        op = From(word_list[-1],(dx,dy))
    
    elif "between" in word_list:
        # Middle of 2 points
        op = Between(word_list[3],word_list[5])

    coords[name] = Coord(op)

with open(file_name) as f:
    for line in f:
        parse_line(line[:-1])


for key in ["SHOVEL"]:
    print(key, ":", coords[key].give_location())