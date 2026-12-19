"""Multi-source Dijkstra over up to 32 maps. Output per map: reachable count and distance sum."""
import os
from heapq import heappush, heappop

def main():
    names = os.listdir("/input")
    with open(os.path.join("/input", names[0]), "rb") as f:
        data = list(map(int, f.read().split()))
    it = iter(data)
    t = next(it)
    lines = []
    for _ in range(t):
        n = next(it); m = next(it); s = next(it)
        hubs = [next(it) for _ in range(s)]
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = next(it); v = next(it); w = next(it)
            adj[u].append((v, w))
        INF = 1 << 62
        dist = [INF] * n
        pq = []
        for h in hubs:
            dist[h] = 0; heappush(pq, (0, h))
        while pq:
            d, u = heappop(pq)
            if d != dist[u]: continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd; heappush(pq, (nd, v))
        cnt = 0; total = 0
        for d in dist:
            if d != INF:
                cnt += 1; total += d
        lines.append(f"{cnt} {total}")
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", names[0].rsplit(".",1)[0] + ".out"), "w") as f:
        f.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()
