from os import listdir


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    order = sorted(range(len(ws)), key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        ru = parent[u]
        if ru != u:
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            parent[u] = ru
        rv = parent[v]
        if rv != v:
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            parent[v] = rv
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            need -= 1
            if not need:
                return total
    return -1


name = listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    answer = solve(f.read())
out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
with open("/output/" + out_name, "w") as f:
    f.write(str(answer) + "\n")
