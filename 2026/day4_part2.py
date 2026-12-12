# file_name = "./day4_part1_test.txt"
file_name = "./day4_part1.txt"



def find_smallest_pattern(unfixed_line):
    line = unfixed_line[:-1]
    # find the number of different cars in this line    
    min_len = len(set(line)-set("?\n"))
    if min_len == 0:
        return 'r'
    
    line_length = len(line)

    for length in range(min_len,line_length):
        # Try to find a pattern of the size length
        pattern = ['?' for _ in range(length)]
        curr_car_idx = 0
        failed = False
        while curr_car_idx < line_length:
            if pattern[curr_car_idx % length] == '?' and line[curr_car_idx] != '?':
                pattern[curr_car_idx % length] = line[curr_car_idx]
            elif pattern[curr_car_idx % length] != '?' and line[curr_car_idx] == '?':
                pass
            elif pattern[curr_car_idx % length] != line[curr_car_idx]:
                failed = True
            curr_car_idx += 1 
        if failed:
            continue
            
        #The pattern matches
        return ''.join(pattern)

    return line

costs = 0
l  = []
with open(file_name) as f:
    for line in f:
        l.append(line[:-1])
        
    costs += len(find_smallest_pattern("".join(l)))

# print(find_smallest_pattern("?tet"))

print(costs)