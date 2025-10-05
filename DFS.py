def dfs(graph, start, goal):
    """
    Performs Depth-First Search to find a path from start to goal.

    Args:
        graph (dict): The graph represented as an adjacency list.
        start: The starting node.
        goal: The target node.

    Returns:
        list: The path from start to goal, or None if no path exists.
    """
    stack = [(start, [start])]  # A stack of (node, path) tuples
    visited = {start}

    while stack:
        (current_node, path) = stack.pop()

        if current_node == goal:
            return path

        # Get neighbors in reverse order to explore them alphabetically/numerically
        for neighbor in sorted(graph.get(current_node, []), reverse=True):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append((neighbor, path + [neighbor]))

    return None # Path not found

# --- Example Usage ---
# A simple graph represented as an adjacency list
graph_dfs_bfs = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

start_node = 'A'
goal_node = 'F'
path = dfs(graph_dfs_bfs, start_node, goal_node)

print(f"DFS Path from {start_node} to {goal_node}: {path}")
# Expected Output: DFS Path from A to F: ['A', 'B', 'E', 'F']