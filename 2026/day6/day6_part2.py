from collections import deque
import numpy as np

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


corners = []

for node in neighbors.keys():
    if len(neighbors[node]) == 2:
        corners.append(node)

# Find 2 corners on the same side of the rectangle
curr_node = corners[0]

to_visit = deque()
visited = set()
to_visit.append(curr_node) 
path = {}

while curr_node not in corners or curr_node == corners[0]:
    curr_node = to_visit.popleft()
    ngbs = neighbors[curr_node]
    visited.add(curr_node)
    for ngb in ngbs :
        if ngb in visited or len(neighbors[ngb])>3:
            continue
        to_visit.append(ngb)
        
        path[ngb] = curr_node
print("Path found !")
# Recreating the path
side_path = [curr_node]
visited = set([corners[0]])
while curr_node != corners[0]:
    visited.add(curr_node)
    curr_node = path[curr_node]
    side_path.append(curr_node)

next_line_start = set(neighbors[curr_node])-visited
grid = [side_path]
n = len(side_path)

while next_line_start:
    first_node = (neighbors[grid[-1][0]] - visited).pop()
    curr_node = first_node
    line = [curr_node]
    idx = 1
    visited.add(curr_node)
    
    while idx < n :
        upper_node = grid[-1][idx]
        curr_node = ((neighbors[curr_node].intersection(neighbors[upper_node])) - visited).pop()
        visited.add(curr_node)
        line.append(curr_node)
        idx+=1

    grid.append(line)
    next_line_start = neighbors[first_node] - visited

np_grid = np.array(grid[::-1])
indexes = []
# Find 1, 2, 3 indexes
for k in [1,2,3,2026]:
    indexes.append(np.argwhere(np_grid == k)[0])

print(indexes)