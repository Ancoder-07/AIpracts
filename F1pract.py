from collections import deque

# ---------- BFS TRAVERSAL ----------
def bfs(adj, n):
    visited = [False] * (n + 1)
    result = []

    for i in range(1, n + 1):
        if not visited[i]:
            q = deque([i])
            visited[i] = True

            while q:
                node = q.popleft()
                result.append(node)

                for nb in adj[node]:
                    if not visited[nb]:
                        visited[nb] = True
                        q.append(nb)

    print("BFS Traversal:", *result)


# ---------- DFS TRAVERSAL ----------
def dfs(adj, n):
    visited = [False] * (n + 1)
    result = []

    def dfs_visit(node):
        visited[node] = True
        result.append(node)

        for nb in adj[node]:
            if not visited[nb]:
                dfs_visit(nb)

    for i in range(1, n + 1):
        if not visited[i]:
            dfs_visit(i)

    print("DFS Traversal:", *result)


# ---------- BFS SEARCH ----------
def bfs_search(adj, n, target):
    visited = [False] * (n + 1)
    q = deque()
    path = []

    for i in range(1, n + 1):
        if not visited[i]:
            visited[i] = True
            q.append(i)

            while q:
                node = q.popleft()
                path.append(node)

                if node == target:
                    print(f"\n[SUCCESS] Node {target} found using BFS")
                    print("Path:", *path)
                    return

                for nb in adj[node]:
                    if not visited[nb]:
                        visited[nb] = True
                        q.append(nb)

    print(f"\n[ERROR] Node {target} not found")


# ---------- DFS SEARCH ----------
def dfs_search(adj, n, target):
    visited = [False] * (n + 1)
    path = []
    found = False

    def dfs_visit(node):
        nonlocal found
        visited[node] = True
        path.append(node)

        if node == target:
            found = True
            return

        for nb in adj[node]:
            if not visited[nb] and not found:
                dfs_visit(nb)

    for i in range(1, n + 1):
        if not visited[i] and not found:
            dfs_visit(i)

    if found:
        print(f"\n[SUCCESS] Node {target} found using DFS")
        print("Path:", *path)
    else:
        print(f"\n[ERROR] Node {target} not found")


# ---------- MAIN ----------
def main():
    print("=== Graph Builder ===")

    n = int(input("Enter number of nodes: "))
    adj = [[] for _ in range(n + 1)]

    edges = int(input("Enter number of edges: "))

    print("Enter edges (u v):")
    for i in range(edges):
        u, v = map(int, input().split())
        adj[u].append(v)
        adj[v].append(u)

    # Show graph
    print("\nAdjacency List:")
    for i in range(1, n + 1):
        print(f"{i} -> {adj[i]}")

    print("\n--- Traversals ---")
    bfs(adj, n)
    dfs(adj, n)

    # Menu
    while True:
        print("\n--- SEARCH MENU ---")
        node = int(input(f"Enter node to search (1 to {n}): "))

        print("1. BFS Search")
        print("2. DFS Search")
        print("3. Exit")
        ch = int(input("Choice: "))

        if ch == 1:
            bfs_search(adj, n, node)
        elif ch == 2:
            dfs_search(adj, n, node)
        elif ch == 3:
            print("Exiting...")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()