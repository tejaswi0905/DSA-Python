from collections import deque
import heapq as hq


# def tree_distances(n, edges):
#     g = {i: [] for i in range(n)}
#     for u, v in edges:
#         g[u].append(v)
#         g[v].append(u)

#     depth = [0]*n
#     sizes = [1]*n

#     def dfs(u, p, d):
#         depth[u] = d

#         for v in g[u]:
#             if v == p:
#                 continue
#             dfs(v, u, d + 1)
#             sizes[u] += sizes[v]

#     dfs(0, -1, 0)

#     ans = [0]*n
#     ans[0] = sum(depth)

#     def reroot(u, p):
#         for v in g[u]:
#             if v == p:
#                 continue
#             ans[v] = ans[u] + (n - 2 * sizes[v])
#             reroot(v, u)
#     reroot(0, -1)
#     return ans


# def counting_paths(n, edges, paths):
#     g = {i: [] for i in range(n)}
#     for u, v in edges:
#         g[u].append(v)
#         g[v].append(u)

#     LOG = 20
#     up = [[-1]*LOG for _ in range(n)]

#     depth = [0]*n
#     values = [0]*n

#     def dfs1(u, p, d):
#         depth[u] = d
#         for v in g[u]:
#             if v == p:
#                 continue
#             up[v][0] = u
#             dfs1(v, u, d + 1)
#     dfs1(0, -1, 0)

#     for k in range(1, LOG):
#         for u in range(n):
#             ancs = up[u][k - 1]
#             if ancs != -1:
#                 up[u][k] = up[ancs][k - 1]

#     def get_kth_par(u, k):
#         if u == -1 or k == 0:
#             return u

#         for jump in range(LOG - 1, -1, -1):
#             if k >= (1 << jump):
#                 u = up[u][jump]
#                 k -= (1 << jump)
#         return u

#     def lca(u, v):
#         du, dv = depth[u], depth[v]
#         if du > dv:
#             diff = du - dv
#             u = get_kth_par(u, diff)
#         if dv > du:
#             diff = dv - du
#             v = get_kth_par(v, diff)

#         if u == v:
#             return u

#         for jump in range(LOG - 1, -1, -1):
#             if up[u][jump] != up[v][jump]:
#                 u = up[u][jump]
#                 v = up[v][jump]
#         return up[u][0]

#     for u, v in paths:
#         l = lca(u, v)
#         values[u] += 1
#         values[v] += 1
#         values[l] -= 1
#         if l != 0:
#             values[up[l][0]] -= 1

#     def dfs(u, p):
#         for v in g[u]:
#             if v == p:
#                 continue
#             dfs(v, u)
#             values[u] += values[v]

#     dfs(0, -1)
#     return values


# def main():
#     n, m = list(map(int, input().split()))
#     edges = []
#     for _ in range(n - 1):
#         edge = list(map(int, input().split()))
#         edges.append([edge[0] - 1, edge[1] - 1])
#     queries = []
#     for _ in range(m):
#         query = list(map(int, input().split()))
#         queries.append([query[0] - 1, query[1] - 1])

#     print(edges, queries)

#     ans = counting_paths(n, edges, queries)
#     print(ans)

# def treedistances(n, edges):
#     g = {i: [] for i in range(1, n + 1)}
#     for u, v in edges:
#         g[u].append(v)
#         g[v].append(u)

#     depth = [0]*(n + 1)
#     subtree_sizes = [0]*(n + 1)
#     ans = [0]*(n + 1)

#     def dfs(u, par, d):
#         depth[u] = d
#         cur_size = 1

#         for v in g[u]:
#             if v == par:
#                 continue
#             ch_size = dfs(v, u, d + 1)
#             cur_size += ch_size

#         subtree_sizes[u] = cur_size
#         return cur_size

#     dfs(1, -1, 0)
#     ans[1] = sum(depth)

#     def dfs2(u, par):
#         s = subtree_sizes[u]
#         ans[u] = ans[par] + n - (2*s)
#         for v in g[u]:
#             if v == par:
#                 continue
#             dfs2(v, u)

#     for ch in g[1]:
#         dfs2(ch, 1)

#     return ans


# def main():
#     n = int(input())
#     edges = []
#     for _ in range(n - 1):
#         edge = list(map(int, input().split()))
#         edges.append(edge)
#     ans = treedistances(n, edges)
#     print(ans)


# main()

# from collections import deque


# def solve(n, edges):
#     g = {i: [] for i in range(n + 1)}
#     for u, v in edges:
#         g[u].append(v)
#         g[v].append(u)

#     def bfs(start, g):
#         max_dist = float("-inf")
#         end = -1
#         dist = [-1] * (n + 1)
#         dist[start] = 0
#         q = deque()
#         q.append((start, 0))

#         while q:
#             node, d = q.popleft()
#             dist[node] = d
#             if d > max_dist:
#                 end = node
#                 max_dist = d
#             for v in g[node]:
#                 if dist[v] == -1:
#                     q.append((v, d + 1))
#         return (dist, end, max_dist)

#     _, u, _ = bfs(1, g)
#     dist_u, v, d = bfs(u, g)
#     dist_v, _, _ = bfs(v, g)

#     ans = []
#     for node in range(1, n + 1):
#         ans.append(max(dist_u[node], dist_v[node]))
#     return ans


# def main():
#     n = int(input())
#     edges = []
#     for _ in range(n - 1):
#         edge = list(map(int, input().split()))
#         edges.append(edge)
#     ans = solve(n, edges)
#     print(ans)


# main()

# def counting_paths(n, edges, queries):
#     g = {i: [] for i in range(1, n + 1)}
#     for u, v in edges:
#         g[u].append(v)
#         g[v].append(u)

#     LOG = 20
#     # up[2][3] should give us the 2^3th or 8th parent of 2
#     up = [[-1]*LOG for _ in range(n+1)]
#     depth = [0]*(n + 1)

#     def dfs(node, par, d):
#         depth[node] = d
#         up[node][0] = par
#         for ch in g[node]:
#             if ch == par:
#                 continue
#             dfs(ch, node, d + 1)

#     dfs(1, -1, 0)

#     for k in range(1, LOG):
#         for u in range(1, n + 1):
#             ansc = up[u][k - 1]
#             if ansc != -1:
#                 up[u][k] = up[ansc][k - 1]

#     def get_kth_par(u, k):
#         if k == 0 or u == -1:
#             return u

#         for jump in range(LOG - 1, -1, -1):
#             if (k >= (1 << jump) and u != -1):
#                 u = up[u][jump]
#                 k -= (1 << jump)
#         return u

#     def get_lca(u, v):
#         du, dv = depth[u], depth[v]
#         if du > dv:
#             u = get_kth_par(u, du - dv)
#         if dv > du:
#             v = get_kth_par(v, dv - du)
#         if u == v:
#             return u

#         for jump in range(LOG - 1, -1, -1):
#             if up[u][jump] != up[v][jump]:
#                 u = up[u][jump]
#                 v = up[v][jump]

#         return up[u][0]


#     count = [0]*(n + 1)

#     for u, v in queries:
#         count[u] += 1
#         count[v] += 1
#         l = get_lca(u, v)
#         count[l] -= 1
#         if l != 1:
#             lp = up[l][0]
#             count[lp] -= 1

#     # bottoms up dfs

#     def bottomsup(node, par):
#         for ch in g[node]:
#             if ch == par:
#                 continue
#             bottomsup(ch, node)
#             count[node] += count[ch]

#     bottomsup(1, -1)
#     return count


# def main():
#     n, m = list(map(int, input().split()))
#     edges = []
#     queries = []
#     for _ in range(n - 1):
#         edge = list(map(int, input().split()))
#         edges.append(edge)
#     for _ in range(m):
#         query = list(map(int, input().split()))
#         queries.append(query)
#     print(edges, queries)
#     ans = counting_paths(n, edges, queries)
#     print(ans)


# main()

# def solve(n, k, edges, unis):
#     g = {i: [] for i in range(n + 1)}
#     for u, v in edges:
#         g[u].append(v)
#         g[v].append(u)

#     is_uni = [False]*(n + 1)
#     for u in unis:
#         is_uni[u] = True
#     total_unis = 2*k

#     ans = 0

#     def dfs(u, p):
#         nonlocal ans

#         if is_uni[u] == True:
#             uni_count = 1
#         else:
#             uni_count = 0
#         for v in g[u]:
#             if v == p:
#                 continue
#             ch_count = dfs(v, u)
#             rest = total_unis - ch_count
#             ans += min(ch_count, rest)
#             uni_count += ch_count
#         return uni_count
#     dfs(1, -1)
#     return ans


# def main():
#     n, k = list(map(int, input().split()))
#     unis = list(map(int, input().split()))
#     edges = []
#     for _ in range(n - 1):
#         edge = list(map(int, input().split()))
#         edges.append(edge)
#     ans = solve(n, k, edges, unis)
#     print(ans)


# main()


def second_best(n, edges, start):
    g = {i: [] for i in range(n + 1)}
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)

    inf = float("inf")
    best = [inf]*(n + 1)
    second = [inf]*(n + 1)
    q = deque()
    q.append((start, 0))

    best[start] = 0
    while q:
        u, cur_time = q.popleft()

        new_time = cur_time + 1
        for v in g[u]:
            if new_time < best[v]:
                second[v] = best[v]
                best[v] = new_time
                q.append((v, new_time))
            elif best[v] < new_time < second[v]:
                second[v] = new_time
                q.append((v, new_time))

    print(best, second)


# This is a new way to write second_best, we can use the fact that when somethign popped out of deque for the first time it is the best distance, when it is popped the second time it is the second best.

def second_best2(n, edges, start=0):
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


'''
When it comes to second best time for an unweighted graph, we need to get it by visiting nodes more than once.
So we can't use the visited in the same way.
'''


# '''
# How to find out if we are in red or green signal ?

# change = 5
# we start at 0
# then 0--1--2--3--4--5 this is green
#      5--6--7--8--9--10 This is red but the moment we reach 10 we are in the green zone.

# we need to figure out how many multpiles of change have we covered ?
# cur_time = 12
# then 12//5 = 2(2 times signal have changed) we are after the 2nd change.
# after 0th change  we are at green
# after 1st change  we are at red
# after 2nd change  we will be at gree again

# If we are after even change then the signal is green, if we are after odd change then the signal is red

# value = (cur_time // change) % change
# if value == 0:
#     we are at green signal
# if value == 1:
#     we are at red signal


# Now how to calculate how much we need to wait if we are in red signal ?

# let cur_time = x*change + y, that means we are y seconds past the change point. So we need to spend (change - y)
# seconds to get the green signal.

# cur_time % change = (x*change + y)%change
# cur_time % change = y%change and since y < change, y%change = y
# so y = cur_time % change
# so wait_time = change - y = change - (cur_time % change)
# '''


# def solve(n, edges, change, travel_time):
#     g = {i: [] for i in range(n + 1)}
#     for u, v in edges:
#         g[u].append(v)
#         g[v].append(u)

#     start = 1

#     inf = float("inf")
#     best = [inf]*(n + 1)
#     second = [inf]*(n + 1)
#     q = deque()
#     q.append((start, 0))

#     best[start] = 0

#     while q:
#         u, cur_time = q.popleft()
#         value = (cur_time // change) % change
#         if value == 1:
#             wait_time = change - (cur_time % change)
#         else:
#             wait_time = 0
#         new_travel_time = cur_time + travel_time + wait_time

#         for v in g[u]:
#             if new_travel_time < best[v]:
#                 second[v] = best[v]
#                 best[v] = new_travel_time
#                 q.append((v, new_travel_time))
#             elif best[v] < new_travel_time < second[v]:
#                 second[v] = new_travel_time
#                 q.append((v, new_travel_time))
#     print(best, second)
#     return second[n]


# n = 2
# edges = [[1, 2]]
# time = 3
# change = 2


# print(solve(n, edges, change, time))

# def solve(r, c, grid):
#     direction = {
#         "R": [0, 1],
#         "L": [0, -1],
#         "U": [-1, 0],
#         "D": [1, 0]
#     }
#     ai, aj = None, None
#     visited = set()

#     def dfs(i, j):
#         nonlocal ai
#         nonlocal aj
#         if (i, j) in visited:
#             return False

#         visited.add((i, j))
#         char = grid[i][j]
#         di, dj = direction[char]
#         ii = i + di
#         jj = j + dj
#         inside = (ii >= 0 and ii < r) and (jj >= 0 and jj < c)
#         if not inside:
#             ai = i
#             aj = j
#             return True
#         val = dfs(ii, jj)
#         return val
#     ans = dfs(0, 0)
#     if ans:
#         return [ai, aj]
#     return []


# def main():
#     r, c = list(map(int, input().split()))
#     grid = []
#     for _ in range(r):
#         row = list(input())
#         grid.append(row)
#     ans = solve(r, c, grid)
#     if not ans:
#         print(-1)
#         return
#     print(ans[0] + 1, ans[1] + 1)


# main()

# def solve(routes, source, target):
#     n = len(routes)
#     source_stop = source
#     target_stop = target
#     stop_to_bus = {}
#     for i in range(n):  # i is the bus
#         route = routes[i]  # route has stops
#         for stop in route:
#             if stop not in stop_to_bus:
#                 stop_to_bus[stop] = []
#             stop_to_bus[stop].append(i)

#     if source not in stop_to_bus or target not in stop_to_bus:
#         return -1

#     visited_stops = set()
#     visited_stops.add(source_stop)

#     q = deque()
#     visited_bus = set()
#     for bus in stop_to_bus[source_stop]:
#         visited_bus.add(bus)
#         q.append((bus, 1))

#     while q:
#         bus, depth = q.popleft()
#         for stop in routes[bus]:
#             if stop == target_stop:
#                 return depth
#             # if this stop is not visited and has another unvisited bus. Then we can also take that bus
#             if stop not in visited_stops:
#                 visited_stops.add(stop)
#                 for new_bus in stop_to_bus[stop]:
#                     if new_bus not in visited_bus:
#                         visited_bus.add(new_bus)
#                         q.append((new_bus, depth + 1))
#     return -1


# # routes = [[1, 2, 7], [3, 6, 7]]
# # source = 1
# # target = 6

# routes = [[7, 12], [4, 5, 15], [6], [15, 19], [9, 12, 13]]
# source = 15
# target = 12

# print(solve(routes, source, target))

'''
def dfs(node):
    # (1) we just entered the node. Before exploring children

    for ch in g[node]:
        # (2) we have access to node and its child, and this is before dfs call on child node
        return_value = dfs(ch)
        # (3)
        # we have done exploring the entire sub-graph/tree of that starts with child node.
        # Again we have access to the node, and child and also what-ever the dfs call on the child node returns
    #(4) we are out of loop, means we have gone through all the children, and their calls, and we are bout to exit the 
    # call stack of dfs(node.
'''


# def solve(n, edges):
#     g = {i: [] for i in range(n + 1)}
#     for u, v in edges:
#         g[u].append(v)
#         g[v].append(u)

#     path = []
#     visited = [False]*(n + 1)

#     def dfs(node):
#         path.append(node)
#         visited[node] = True

#         for ch in g[node]:
#             if visited[ch] == True:
#                 continue
#             dfs(ch)
#             path.append(node)
#     dfs(1)
#     return path


# n = 5
# edges = [[1, 2], [1, 3], [2, 4], [2, 5]]

# print(solve(n, edges))