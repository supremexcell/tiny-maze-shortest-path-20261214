import os
from collections import deque
x=os.listdir('/input')[0]
n=iter(open("/input/" + x).read().split())
out = open("/output/" + x[:-2] + 'out', 'w')
for row in range(int(next(n))):
        value = int(next(n))
        line = int(next(n)) + 1
        rows = "#".join(next(n) for row in range(value)) + "#" * line
        start = rows.find("E")
        dist = [-1] * len(rows)
        dist[start] = 0
        queue = deque([start])
        while queue:
                node = queue.popleft()
                for nxt in (node - line, node + line, node + 1, node - 1):
                        if rows[nxt] > "#" and dist[nxt] == -1:
                                dist[nxt] = dist[node] + 1
                                queue.append(nxt)
        print(dist[rows.find("S")], file = out)