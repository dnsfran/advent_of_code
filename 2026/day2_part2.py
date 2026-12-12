pattern = "roygbv"
search_pattern = pattern[0] + pattern[1:][::-1]
pattern_lenght = len(pattern)
idxs = {}
app = {}
curr_car = "r"

for idx,car in enumerate(pattern):
    idxs[car] = idx
    app[car] = 0
file_name = "./day2_part1.txt"

dist = 0

with open(file_name) as f:
    for line in f:            
        for car in line:
            app[car]+=1


for car in search_pattern:
    if app[car] != 0:
        curr_dis = idxs[car] - idxs[curr_car]
        if curr_dis < 1:
            curr_dis += pattern_lenght
        curr_car = car
        dist += curr_dis
        dist += pattern_lenght * (app[car]-1)
        

print(dist)