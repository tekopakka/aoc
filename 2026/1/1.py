with open("input.txt") as f:
    data = f.read()
import time

lines = data.splitlines()
start_time = time.time()
freqs = {}
for line in lines:
    if line not in freqs:
        freqs[line] = 0
    freqs[line] += 1
ans = 1
for i in range(3):
    max_count = max(freqs.values())
    for key, value in freqs.items():
        if value == max_count:
            ans *= int(key)
            del freqs[key]
            break
#print(ans)
print("Part 1 execution time: {:.2f}ms".format((time.time() - start_time)*1000))

start_time = time.time()
ans2 = 1
for i in range(3):
    min_count = min(freqs.values())
    for key, value in freqs.items():
        if value == min_count:
            ans2 *= int(key)
            del freqs[key]
            break
#print(ans2)
print("Part 2 execution time: {:.2f}ms".format((time.time() - start_time)*1000))

