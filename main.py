from os import listdir


def mst(data):
    """Return the exact MST weight, or -1 if the graph is disconnected."""
    fields = map(int, data.split())
    vertex_count = next(fields)
    edge_count = next(fields)
    remaining = vertex_count - 1
    if remaining == 0:
        return 0
    if edge_count < remaining:
        return -1

    # Keep each edge in a single integer so sorting orders it by signed weight.
    endpoint_bits = remaining.bit_length()
    endpoint_mask = (1 << endpoint_bits) - 1
    weight_shift = 2 * endpoint_bits
    edges = [
        (weight << weight_shift) | (u << endpoint_bits) | v
        for u, v, weight in zip(fields, fields, fields)
        if u != v
    ]
    usable_edges = len(edges)
    if usable_edges < remaining:
        return -1
    # With exactly n - 1 usable edges, any spanning tree must use all of them.
    if usable_edges > remaining:
        edges.sort()

    # Roots store negative component sizes. Other entries point to parents.
    parent = [-1] * vertex_count
    total = 0
    for edge in edges:
        u = (edge >> endpoint_bits) & endpoint_mask
        v = edge & endpoint_mask
        p = parent[u]
        while p >= 0:
            grandparent = parent[p]
            if grandparent < 0:
                u = p
                break
            parent[u] = grandparent
            u = grandparent
            p = parent[grandparent]
        q = parent[v]
        while q >= 0:
            grandparent = parent[q]
            if grandparent < 0:
                v = q
                break
            parent[v] = grandparent
            v = grandparent
            q = parent[grandparent]
        if u == v:
            continue
        u_size = parent[u]
        v_size = parent[v]
        if u_size > v_size:
            u, v = v, u
        parent[u] = u_size + v_size
        parent[v] = u
        total += edge >> weight_shift
        remaining -= 1
        if remaining == 0:
            return total
    return -1


def main():
    input_name, = listdir("/input")
    output_name = input_name[:-3] + ".out"
    with open(f"/input/{input_name}", "rb") as source:
        result = mst(source.read())
    with open(f"/output/{output_name}", "w") as target:
        target.write(f"{result}\n")


if __name__ == "__main__":
    main()
