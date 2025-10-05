from collections import deque

def bfs(graph, start, goal):
    """
    Performs Breadth-First Search to find the shortest path from start to goal.

    Args:
        graph (dict): The graph represented as an adjacency list.
        start: The starting node.
        goal: The target node.

    Returns:
        list: The shortest path from start to goal, or None if no path exists.
    """
    queue = deque([(start, [start])])  # A queue of (node, path) tuples
    visited = {start}

    while queue:
        (current_node, path) = queue.popleft()

        if current_node == goal:
            return path

        for neighbor in sorted(graph.get(current_node, [])):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None # Path not found
