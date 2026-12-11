from os import listdir


def mst(data):
    """Return the exact MST weight, or -1 if the graph is disconnected."""
    tokens = iter(list(map(int, data.split())))
    n = next(tokens)
    m = next(tokens)
    remaining = n - 1
    if remaining == 0:
        return 0
    if m < remaining:
        return -1

    # The two 16-bit endpoints occupy the low bits, below the weight.
    edges = [(w << 32) | (u << 16) | v
             for u, v, w in zip(tokens, tokens, tokens) if u != v]
    edges.sort()
    # Non-roots store a parent index. Roots store their negative component size.
    parent = [-1] * n
    total = 0
    for edge in edges:
        u = (edge >> 16) & 0xFFFF
        v = edge & 0xFFFF
        p = parent[u]
        while p >= 0:
            grandparent = parent[p]
            if grandparent < 0:
                u = p
                break
            parent[u] = grandparent
            u = grandparent
            p = parent[u]
        p = parent[v]
        while p >= 0:
            grandparent = parent[p]
            if grandparent < 0:
                v = p
                break
            parent[v] = grandparent
            v = grandparent
            p = parent[v]
        if u == v:
            continue
        if parent[u] > parent[v]:
            u, v = v, u
        parent[u] += parent[v]
        parent[v] = u
        total += edge >> 32
        remaining -= 1
        if remaining == 0:
            return total
    return -1


def main():
    name, = listdir("/input")
    with open("/input/" + name, "rb") as source:
        result = mst(source.read())
    with open("/output/" + name[:-3] + ".out", "w") as target:
        target.write(f"{result}\n")


if __name__ == "__main__":
    main()
