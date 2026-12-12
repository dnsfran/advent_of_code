app = {}

file_name = "./day1_part1.txt"
top_k = 3

with open(file_name) as f:
    for line in f:            
        x = int(line)
        app[x] = app.get(x, 0) + 1

res_list = [] 
for key in app.keys():
    print("res_list before :", res_list)
    print("Value : " + str (key) + ", number of appearance : " + str(app[key]))
    if len(res_list) < top_k:
        print("Added")
        res_list.append((key, app[key]))
        res_list.sort(key= lambda x : x[1], reverse= False)

    elif res_list[top_k-1][1] > app[key]:
        print("Added")
        res_list.pop()
        res_list.append((key, app[key]))
        res_list.sort(key= lambda x : x[1], reverse= False)
print(app)


value = 1
for res in res_list:
    val, nbr = res
    print(val)
    value *= val

print(value)