# file_name = "./test.txt"
file_name = "./real_input.txt"
import math

with open(file_name) as f:
    for i,line in enumerate(f):
        if i == 0:
            seed = (line[:-1].split(':')[1])[1:]
        elif i == 1:
            start = int((line[:-1].split(':')[1]))
        elif i == 2:
            pwd_length = int(line.split(':')[1])

l = len(seed)


# Build intervals 
total_len = len(seed)
i = 1
test = False
offset = 100000000000000 if not test else 0
targeted_len = offset + 10000

curr_len = len(seed)

target_lenght = start + pwd_length

i = 1
while curr_len < target_lenght:
    seed += seed[i-1:2*i-1][::-1]
    curr_len +=i
    i +=1

i = 1
print("Started")
intervals = []
while targeted_len > total_len:
    intervals.append(total_len)
    i += 1 
    total_len += i
    # if total_len < 5000 : print(i)
intervals.append(total_len)
print("Ended")



def test_interval(i,x):
    if i < 0:
        print(i)
        return
    return intervals[i] < x and intervals[i+1] >= x

def find_prev_idx(idx):
    prev_interval_start = int(math.sqrt(2*idx - l)) - 1
    while not test_interval(prev_interval_start,idx):
        if idx == l :
            return 0
        if intervals[prev_interval_start] < idx:
            prev_interval_start +=1
        else :
            prev_interval_start -=1

    lower_limit = intervals[prev_interval_start]

    offset = idx - lower_limit
    prev_idx = 2 * prev_interval_start - offset + l//2 - 1
    return prev_idx

# target_length = 1000

sol = ''
idx_start = offset + start

for i in range(pwd_length):
    idx = idx_start + i - 1
    # print("###############")
    while idx >= l:
        print(idx)

        idx = find_prev_idx(idx)
    sol += seed[idx]


print(sol)
# print("vgqwghpqwmbhpqvq")
print(sol == "vgqwghpqwmbhpqvq")