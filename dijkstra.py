import heapq
import sys

# =uwu=
def dijkstra(adj, src):

    V = len(adj)

    # priority queue storing pairs of (distance, node)
    pq = []

    dist = [sys.maxsize] * V

    # distance from source to itself = 0
    dist[src] = 0
    heapq.heappush(pq, (0, src))

    # number of times a distance label is updated (relaxation improvements)
    updates = 0

    # iterate until all reachable vertices are finalized
    while pq:
        d, u = heapq.heappop(pq)

        # if the distance we popped is greater than the current known distance to u, skip it
        if d > dist[u]:
            continue

        # relaxation step for all adjacent vertices of u
        for v, w in adj[u]:

            # if a shorter path to v is found through u, update the distance and add it to the priority queue
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                updates += 1
                heapq.heappush(pq, (dist[v], v))

    # return final shortest distances from source node and the update count
    return dist, updates


def build_graph_a():
    # fig nodes are labeled 1..6 in the diagram
    # convert to 0-based indices here
    n = 6
    adj = [[] for _ in range(n)]

    def add(u, v, w):
        adj[u - 1].append((v - 1, w))

    add(1, 2, 2)
    add(1, 3, 8)
    add(2, 3, 5)
    add(3, 2, 6)
    add(2, 4, 3)
    add(3, 4, 1)
    add(3, 5, 0)
    add(4, 5, 7)
    add(5, 4, 4)
    add(4, 6, 6)
    add(5, 6, 2)

    return adj


def build_graph_b():
    # figure 4.15(b) nodes are labeled 1..12 in the diagram
    # convert to 0-based indices here.
    n = 12
    adj = [[] for _ in range(n)]

    def add(u, v, w):
        adj[u - 1].append((v - 1, w))

    # top row
    add(1, 4, 10)
    add(4, 7, 11)
    add(7, 10, 9)

    # left column
    add(1, 2, 5)
    add(2, 3, 7)

    # middle column
    add(4, 5, 3)
    add(5, 6, 3)

    # right-middle column
    add(7, 8, 2)
    add(8, 9, 0)

    # right column
    add(10, 11, 2)
    add(11, 12, 4)

    # middle row (left to right)
    add(2, 5, 1)
    add(5, 8, 7)
    add(8, 11, 1)

    # bottom row (left to right)
    add(3, 6, 4)
    add(6, 9, 5)
    add(9, 12, 12)

    return adj


if __name__ == "__main__":
    src = 0

    adj_a = build_graph_a()
    dist_a, updates_a = dijkstra(adj_a, src)
    print("Graph (a) distances from node 1:")
    print(*dist_a)
    print(f"Graph (a) distance updates: {updates_a}")

    adj_b = build_graph_b()
    dist_b, updates_b = dijkstra(adj_b, src)
    print("Graph (b) distances from node 1:")
    print(*dist_b)
    print(f"Graph (b) distance updates: {updates_b}")


#Graph (a) distances from node 1:
#0 2 7 5 7 9
#Graph (a) distance updates: 8
#Graph (b) distances from node 1:
#0 5 12 10 6 9 21 13 13 30 14 18