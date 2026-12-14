file_name = "./day3_part1.txt"

squares = 0
map = []

with open(file_name) as f:
    for idx,line in enumerate(f):
        map.append([])            
        for car in line:
            if car == '#':
                map[idx].append(1)
            else:
                map[idx].append(0)

n = len(map)

for i in range(n):
    for j in range(n):
        if map[i][j] == 1:
            for k in range(1,min(n-j,n-i)):
                if map[i][j+k] == 1 and map[i+k][j] == 1 and map[i+k][j+k] == 1:
                    squares +=1
                    print(i, j, k)


print(squares)