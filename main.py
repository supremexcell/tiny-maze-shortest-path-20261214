import os
import sys
from collections import deque


def main():
    name = os.listdir("/input")[0]
    t = open("/input/" + name).read().split()
    out = open("/output/" + name[:-3] + ".out", "w")
    for _ in range(int(t.pop(0))):
        r = int(t.pop(0))
        w = int(t.pop(0)) + 1
        s = "#".join(t.pop(0) for _ in range(r)) + "#" * w
        dist = [-1] * len(s)
        start = s.find("E")
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in (node + 1, node - 1, node - w, node + w):
                if s[nxt] > "#" and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[s.find("S")], file=out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
