# Multi-source Dijkstra over up to 32 directed weighted maps.
# Reads the single file in /input, writes one "reachable sum" line per map
# to the matching file in /output.
#
# Speed notes:
# - The whole input is split into byte tokens once; each map's edge columns
#   are converted with map(int, ...) over strided token slices, so no list
#   of every integer in the file is ever built.
# - Roads are packed into one int per road, (target << 20) | weight
#   (target < 5000, weight <= 10^6 < 2^20), in per-node adjacency lists.
# - Heap entries are packed too, (distance << 13) | node, so the C heap
#   compares plain ints. The heap comes from _heapq, the C accelerator
#   behind heapq, which avoids compiling heapq.py on every run.
# - When a sample of the weights is all single-digit and the build then
#   confirms every weight is at most 15, a 16-bucket Dial ring replaces
#   the heap: queued distances always lie within max-weight of the
#   smallest queued distance, so a ring wider than that never aliases.

from os import listdir, environ
from _heapq import heappush, heappop, heapify

INF = 10 ** 18


def heap_solve(adj, hubs, n):
    dist = [INF] * n
    heap = hubs[:]
    for h in hubs:
        dist[h] = 0
    heapify(heap)
    push = heappush
    pop = heappop
    count = 0
    total = 0
    while heap:
        key = pop(heap)
        u = key & 8191
        d = key >> 13
        if d != dist[u]:
            continue
        count += 1
        total += d
        if count == n:
            break
        for e in adj[u]:
            v = e >> 20
            nd = d + (e & 1048575)
            if nd < dist[v]:
                dist[v] = nd
                push(heap, nd << 13 | v)
    return count, total


def dial_solve(adj, hubs, n):
    # Every weight is at most 15 (checked while building adjacency).
    dist = [INF] * n
    buckets = [[] for _ in range(16)]
    for h in hubs:
        dist[h] = 0
        buckets[0].append(h)
    count = 0
    total = 0
    d = 0
    queued = len(hubs)
    while queued:
        bucket = buckets[d & 15]
        while bucket:
            u = bucket.pop()
            queued -= 1
            if dist[u] != d:
                continue
            count += 1
            total += d
            if count == n:
                return count, total
            for e in adj[u]:
                v = e >> 20
                nd = d + (e & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    buckets[nd & 15].append(v)
                    queued += 1
        d += 1
    return count, total


def main():
    indir = environ.get('MAKEFUN_INPUT_DIR') or '/input'
    outdir = environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    name = listdir(indir)[0]
    with open(indir + '/' + name, 'rb') as f:
        toks = f.read().split()
    out = []
    i = 1
    for _ in range(int(toks[0])):
        n = int(toks[i])
        m = int(toks[i + 1])
        s = int(toks[i + 2])
        i += 3
        hubs = list(map(int, toks[i:i + s]))
        i += s
        a = i
        b = i + 3 * m
        i = b
        adj = [[] for _ in range(n)]
        # Candidate for the Dial ring only when the first weights sampled
        # are all single-digit; the build below verifies the whole map.
        if m and len(max(toks[a + 2:a + 386:3], key=len)) == 1:
            maxw = 0
            for u, v, w in zip(map(int, toks[a:b:3]),
                               map(int, toks[a + 1:b:3]),
                               map(int, toks[a + 2:b:3])):
                adj[u].append(v << 20 | w)
                if w > maxw:
                    maxw = w
            if maxw <= 15:
                count, total = dial_solve(adj, hubs, n)
                out.append(f'{count} {total}')
                continue
        else:
            for u, v, w in zip(map(int, toks[a:b:3]),
                               map(int, toks[a + 1:b:3]),
                               map(int, toks[a + 2:b:3])):
                adj[u].append(v << 20 | w)
        count, total = heap_solve(adj, hubs, n)
        out.append(f'{count} {total}')
    with open(outdir + '/' + name[:-3] + '.out', 'w') as f:
        f.write('\n'.join(out) + '\n')


main()
