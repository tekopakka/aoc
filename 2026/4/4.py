import time
from math import ceil
with open("input.txt") as f:
    data = f.read()
lines = data.splitlines()
start_time = time.time()
ans = 0
possible_colors = ["r", "o", "y", "g", "b", "v"]

for line in lines:
    i = 1
    while i < len(line):
        sub_str = line[:i]
        test_line = sub_str * ceil(len(line) / i)
        test_line = test_line[:len(line)]
        j = 0
        used_wilds = []
        match = True
        while j < len(line):
            if line[j] != test_line[j] and line[j] != "?" and test_line[j] != "?":
                match = False
                break
            elif line[j] == "?" and test_line[j] != "?":
                pass
            elif line[j] == "?" and test_line[j] == "?":
                pass
            elif test_line[j] == "?" and line[j] != "?":
                index = j % len(sub_str)
                if index in used_wilds:
                    match = False
                    break
                used_wilds.append(index)
                sub_str = sub_str[:index] + line[j] + sub_str[index+1:]

                test_line = sub_str * ceil(len(line) / i)
                test_line = test_line[:len(line)]
                if test_line[j] != line[j] and test_line[j] != "?":
                    match = False
                    break
            
            j += 1
        if j == len(line) and match:
            print(line, test_line, sub_str)
            ans += len(sub_str)
            break
           
        i += 1

print("Part 1 execution time: {:.2f}ms".format((time.time() - start_time)*1000))
print("Part 1 answer: {}".format(ans))