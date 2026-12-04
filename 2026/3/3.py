import time
with open("input.txt") as f:
    data = f.read()
lines = data.splitlines()
start_time = time.time()

i = 0
ans2 = 0
while i < len(lines):
    line = lines[i]
    j = 0
    while j < len(line)-1:
        if line[j] == "#":
            k = i
            while k < len(lines)-1:
                l = j+1
                while l < len(line):
                    if lines[k][l] == "#":
                        #Found a pair of "#" characters. Now checking if a square can be formed with these as diagonal corners.
                        di = k - i
                        dj = l - j
                        if j-di < 0 or l-di < 0:
                            l += 1
                            continue
                        try:
                            if lines[i+dj][j-di] == "#" and lines[k+dj][l-di] == "#":
                               ans2 += 1

                        except IndexError:
                            pass
                    l += 1
                k += 1
        j += 1
    i += 1

print("Part 2 execution time: {:.2f}ms".format((time.time() - start_time)*1000))
print("Part 2 answer: {}".format(ans2))