from collections import deque

'''
LC/2045.
Now we need to find out if we are in green light or red light. 
Then if we are in red light what is the wait time for us.

let say cur_time = 7, and change = 5 and we start from t = 0

0--1--2--3--4--5 Upto 5 it is green, but from 5 it is red up to 10
5--6--7--8--9--10 Upto 10 it is red, but from 10 it is gree.

val = cur_time//change<--->(int division), that will give us how many cycles of change took place, if we are currently in an even cycle then the light is green, if we currently in an odd cycle then we are in red ligth.

First we need to know how many seconds we are past the change, 
time_pass = cur_time % change
wait_time = chage - cur_time%change

'''

'''
This is a new way of finding out the 2nd shortest distance that we can reach node in a graph.
'''


def second_best(n, edges, start=0):
    g = {i: [] for i in range(n)}
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)

    inf = float("inf")
    q = deque()

    dist1 = [inf]*n
    dist2 = [inf]*n

    q.append((start, 0))

    while q:
        node, d = q.popleft()
        if dist1[node] == inf:
            dist1[node] = d
            for ch in g[node]:
                q.append((ch, d + 1))
        elif dist2[node] == inf:
            dist2[node] = d
            for ch in g[node]:
                q.append((ch, d + 1))

    print(dist1, dist2)


class RollbackDsu:
    def __init__(self, n):
        self.n = n
        self.par = [i for i in range(n)]
        self.rank = [1 for i in range(n)]
        self.history = []

    def find(self, x):
        while self.par[x] != x:
            x = self.par[x]
        return x

    def union(self, u, v):
        pu, pv = self.find(u), self.find(v)
        if pu == pv:
            return
        if self.rank[pu] < self.rank[pv]:
            pu, pv = pv, pu

        self.history.append((pv, self.par[pv], pu, self.rank[pu]))
        self.rank[pu] += self.rank[pv]
        self.par[pv] = pu

    def snapshot(self):
        return len(self.history)

    def rollback(self, k):
        while len(self.history) > k:
            p2, old_par_p2, p1, old_size_p1 = self.history.pop()
            self.par[p2] = old_par_p2
            self.rank[p1] = old_size_p1


class SegTreeNode:
    def __init__(self, start_time, end_time):
        self.start_time = start_time
        self.end_time = end_time

        self.edges = []

        self.left = None
        self.right = None


def dynamic_connectivity(n, operations):
    k = len(operations)
    active_edges = {}
    edge_lifetime = []
    queries_at_time = [None]*(k + 1)

    for time in range(1, k + 1):
        cur_op = operations[time - 1]
        op_type, u, v = cur_op
        edge = tuple(sorted((u, v)))

        if op_type == 1:
            active_edges[edge] = time
        elif op_type == 2:
            start_time = active_edges.pop(edge)
            edge_lifetime.append((edge, start_time, time))
        elif op_type == 3:
            queries_at_time[time] = edge

    for active_edge in active_edges:
        start_time = active_edges[active_edge]
        end_time = k + 1
        edge_lifetime.append((active_edge, start_time, end_time))

    def build_seg_tree(start_time, end_time):
        cur_node = SegTreeNode(start_time, end_time)
        if end_time - start_time == 1:
            return cur_node
        m = (start_time + end_time)//2
        cur_node.left = build_seg_tree(start_time, m)
        cur_node.right = build_seg_tree(m, end_time)
        return cur_node

    rootNode = build_seg_tree(1, k + 1)

    def add_edge_to_node(node, edge, l, r):
        node_start, node_end = node.start_time, node.end_time - 1
        edge_start, edge_end = l, r - 1

        # no overlap case
        if (node_end < edge_start) or (edge_end < node_start):
            return
        # complete overlap case
        if (edge_start <= node_start) and (edge_end >= node_end):
            node.edges.append(edge)
            return
        add_edge_to_node(node.left, edge, l, r)
        add_edge_to_node(node.right, edge, l, r)

    for edge, l, r in edge_lifetime:
        add_edge_to_node(rootNode, edge, l, r)

    rollback_dsu = RollbackDsu(n)
    answer = []

    def dfs(node):
        snap = rollback_dsu.snapshot()

        for u, v in node.edges:
            rollback_dsu.union(u, v)

        if node.end_time - node.start_time == 1:
            cur_time = node.start_time
            if queries_at_time[cur_time] is not None:
                u, v = queries_at_time[cur_time]
                pu, pv = rollback_dsu.find(u), rollback_dsu.find(v)
                answer.append(pu == pv)
        else:
            dfs(node.left)
            dfs(node.right)

        rollback_dsu.rollback(snap)

    dfs(rootNode)
    return answer


# n = 6

# operations = [
#     [1, 0, 1],   # 0-1
#     [1, 1, 2],   # 1-2
#     [1, 3, 4],   # 3-4

#     [3, 0, 2],   # QUERY 0-2
#     [3, 0, 4],   # QUERY 0-4

#     [1, 2, 3],   # 2-3

#     [3, 0, 4],   # QUERY 0-4

#     [2, 1, 2],   # REMOVE 1-2

#     [3, 0, 4],   # QUERY 0-4
#     [3, 1, 4],   # QUERY 1-4
# ]

# print(dynamic_connectivity(n, operations))


def weighted_lca(n, edges, queries):
    g = {i: [] for i in range(n)}

    for u, v, w in edges:
        g[u].append((v, w))
        g[v].append((u, w))

    depth = [0]*n
    weight_to_root = [0]*n

    LOG = 20
    up = [[-1]*LOG for _ in range(n)]
    upWeight = [[0]*LOG for _ in range(n)]
    upMax = [[0]*LOG for _ in range(n)]

    def dfs(u, par, d, cur_weight):
        depth[u] = d
        weight_to_root[u] = cur_weight

        for v, w in g[u]:
            if v == par:
                continue
            up[v][0] = u
            upWeight[v][0] = w
            upMax[v][0] = w
            dfs(v, u, d + 1, cur_weight + w)
    dfs(0, -1, 0, 0)

    # now fill the up, and upMax, and upWeight each stage at a time for all nodes
    for k in range(1, LOG):
        for u in range(n):
            ansc = up[u][k - 1]
            if ansc != -1:
                up[u][k] = up[ansc][k - 1]
                upWeight[u][k] = up[u][k - 1] + up[ansc][k - 1]
                upMax[u][k] = max(up[u][k - 1], up[ansc][k - 1])

    def get_kth_par(u, k):
        if k == 0 or u == -1:
            return u

        for jump in range(LOG - 1, -1, -1):
            if (k >= (1 << jump)) and (u != -1):
                u = up[u][jump]
                k -= (1 << jump)
        return u

    def get_lca(u, v):
        du, dv = depth[u], depth[v]
        if du > dv:
            u = get_kth_par(u, du - dv)
        if dv > du:
            v = get_kth_par(v, dv - du)
        if u == v:
            return u
        for jump in range(LOG - 1, -1, -1):
            if up[u][jump] != up[v][jump]:
                u = up[u][jump]
                v = up[v][jump]
        return up[u][0]

    def max_edge_in_path(u, v):
        du, dv = depth[u], depth[v]
        maxEdge = float("-inf")

        if du > dv:
            diff = du - dv
            for jump in range(LOG - 1, -1, -1):
                if (diff >= (1 << jump)):
                    maxEdge = max(maxEdge, upMax[u][jump])
                    u = up[u][jump]
                    diff -= (1 << jump)
        if dv > du:
            diff = dv - du
            for jump in range(LOG - 1, -1, -1):
                if (diff >= (1 << jump)):
                    maxEdge = max(maxEdge, upMax[v][jump])
                    v = up[v][jump]
                    diff -= (1 << jump)
        if u == v:
            return maxEdge

        for jump in range(LOG - 1, -1, -1):
            if up[u][jump] != up[v][jump]:
                maxEdge = max(maxEdge, upMax[u][jump], upMax[v][jump])
                u = up[u][jump]
                v = up[v][jump]

        return max(maxEdge, upMax[u][0], upMax[v][0])

    ans = []
    for u, v in queries:
        ans.append(max_edge_in_path(u, v))
    return ans


# wEdges = [[0, 1, -8], [0, 2, 4], [0, 3, -1], [1, 4, -10], [1, 5, 5], [1, 6, 3], [4, 7, -5],
#           [6, 8, -3], [2, 9, 4], [2, 10, -8], [3, 11, 1], [3, 12, -6], [3, 13, -9], [3, 14, -4], [7, 15, 30]]

# print(weighted_lca(16, wEdges, [[9, 14], [2, 9], [15, 8]]))


def get_centers(n, edges):
    degree = [0]*n
    g = {i: [] for i in range(n)}

    for u, v in edges:
        g[u].append(v)
        g[v].append(u)
        degree[u] += 1
        degree[v] += 1

    leaves = []
    for u in range(n):
        if degree[u] == 1:
            leaves.append(u)

    count = len(leaves)
    while count < n:
        new_leaves = []
        for u in leaves:
            for v in g[u]:
                degree[v] -= 1
                if degree[v] == 1:
                    new_leaves.append(v)
        count += len(new_leaves)
        leaves = new_leaves
    return leaves


# edges1 = [[0, 1], [0, 2], [0, 3], [1, 4]]
# n1 = 5

# edges2 = [[0, 1], [0, 2], [0, 3]]
# n2 = 4

# edges3 = [[0, 2], [2, 3], [0, 4], [0, 1]]
# n3 = 5

# print(get_centers(n1, edges1))
# print(get_centers(n2, edges2))

class Node:
    def __init__(self, val, ch=[]):
        self.val = val
        self.ch = []


def rootedTree(n, edges, start=0):
    g = {i: [] for i in range(n)}
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)

    rootNode = Node(start)

    def dfs(node, par):
        for ch_val in g[node.val]:
            if par is not None and ch_val == par.val:
                continue
            chNode = Node(ch_val)
            dfs(chNode, node)
            node.ch.append(chNode)
    dfs(rootNode, None)
    return rootNode


def treversal(node):
    print(node.val)
    for chNode in node.ch:
        treversal(chNode)


# edges = [[0, 1], [0, 2], [0, 3], [1, 4]]
# n = 5

# rootNode = rootedTree(n, edges, 0)
# treversal(rootNode)
