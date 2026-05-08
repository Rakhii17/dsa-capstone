from collections import deque


def bfs_shortest_path(graph, start, goal):
    visited = set()
    queue = deque([[start]])

    if start == goal:
        return [start]

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node not in visited:
            neighbors = graph.get_friends(node)

            for neighbor in neighbors:
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)

                if neighbor == goal:
                    return new_path

            visited.add(node)

    return None


def dfs_depth(graph, start, depth):
    visited = set()
    result = []

    def dfs(node, current_depth):
        if current_depth > depth:
            return

        visited.add(node)
        result.append(node)

        for neighbor in graph.get_friends(node):
            if neighbor not in visited:
                dfs(neighbor, current_depth + 1)

    dfs(start, 0)

    return result