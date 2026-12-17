import os

name = os.listdir('/input')[0]
lines = open('/input/' + name).read().split('\n')
R, C, T = map(int, lines[0].split())
grid = [[ch == '#' for ch in row] for row in lines[1:R + 1]]
for _ in range(T):
    new = []
    for i in range(R):
        row = []
        for j in range(C):
            s = 0
            for a in range(max(i - 1, 0), min(i + 2, R)):
                for b in range(max(j - 1, 0), min(j + 2, C)):
                    s += grid[a][b]
            s -= grid[i][j]
            row.append(s == 3 or (s == 2 and grid[i][j]))
        new.append(row)
    grid = new
out = ''.join(''.join('#' if c else '.' for c in row) + '\n' for row in grid)
open('/output/' + name[:-3] + '.out', 'w').write(out)
