# file_name = "./test.txt"
file_name = "./real_input.txt"


with open(file_name) as f:
    for i,line in enumerate(f):
        if i == 0:
            seed = (line[:-1].split(':')[1])[1:]
        elif i == 1:
            start = int((line[:-1].split(':')[1]))
        elif i == 2:
            pwd_length = int(line.split(':')[1])

curr_len = len(seed)

target_lenght = start + pwd_length

i = 1
while curr_len < target_lenght:
    seed += seed[i-1:2*i-1][::-1]
    curr_len +=i
    i +=1

print(seed[start-1: pwd_length+start-1])