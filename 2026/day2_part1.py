pattern = "roygbv"
pattern_lenght = len(pattern)
idxs = {}
curr_car = "r"

for idx,car in enumerate(pattern):
    idxs[car] = idx

file_name = "./day2_part1.txt"

dist = 0

with open(file_name) as f:
    for line in f:            
        for car in line:
            curr_dis = idxs[car] - idxs[curr_car]
            if curr_dis < 1:
                curr_dis += pattern_lenght
            dist += curr_dis
            curr_car = car


print(dist)