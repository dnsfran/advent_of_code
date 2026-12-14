# file_name = "./day6_part1_test.txt"
file_name = "./day6_part1.txt"

neighbors =  {}

with open(file_name) as f:
    for line in f:
        curr_node, lst_ngb = line.split("-")
        node = int(curr_node)
        ngbs = lst_ngb.split(",")
        for ngb in ngbs:
            neighbors[node] = neighbors.get(node,set()).union(set([int(ngb)]))
            neighbors[int(ngb)] = neighbors.get(int(ngb),set()).union(set([node]))

to_visit = []
corners = []

for node in neighbors.keys():
    if len(neighbors[node]) == 2:
        to_visit.append(node)
        corners.append(node)

while True:
    new_to_visit = []
    while to_visit:
        curr_node = to_visit.pop()
        ngbs = neighbors.pop(curr_node)
        for node in ngbs:
            neighbors[node].remove(curr_node)
            if len(neighbors[node]) == 2:
                new_to_visit.append(node)
    to_visit = new_to_visit
    if len(to_visit) < 2:
        break

print(to_visit)