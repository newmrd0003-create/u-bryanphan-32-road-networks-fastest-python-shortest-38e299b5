import os
from _heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    p = 1
    out = []
    append_out = out.append
    for _ in range(nums[0]):
        n = nums[p]
        m = nums[p + 1]
        s = nums[p + 2]
        p += 3
        hubs = nums[p:p + s]
        p += s
        if not m:  # no roads: only the distinct hubs, all at distance 0
            append_out(f"{s} 0")
            continue
        adj = [[] for _ in range(n)]
        end = p + 3 * m
        while p < end:
            adj[nums[p]].append((nums[p + 1], nums[p + 2]))
            p += 3
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                heap.append(h)
        # heap holds packed (dist << 13) | node; hubs are dist 0, N <= 5000 < 8192
        heap.sort()
        while heap:
            cur = heappop(heap)
            d = cur >> 13
            u = cur & 8191
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd << 13) | v)
        count = n - dist.count(INF)
        append_out(f"{count} {sum(dist) - INF * (n - count)}")
    return ("\n".join(out) + "\n").encode()


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        result = solve(data)
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open("/output/" + out_name, "wb") as f:
            f.write(result)
    else:
        import sys
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
