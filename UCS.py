import heapq

def ucs(graph, start, goal):
    """
    Performs Uniform Cost Search to find the cheapest path from start to goal.

    Args:
        graph (dict): The weighted graph. Format: {'node': [('neighbor', cost), ...]}
        start: The starting node.
        goal: The target node.

    Returns:
        tuple: A tuple containing the total cost and the path list,
               or (None, None) if no path exists.
    """
    # Priority queue stores tuples of (cost, path)
    priority_queue = [(0, [start])]
    visited = set()

    while priority_queue:
        # Get the path with the smallest cost
        (cost, path) = heapq.heappop(priority_queue)
        current_node = path[-1]

        if current_node in visited:
            continue

        visited.add(current_node)

        if current_node == goal:
            return (cost, path)

        for neighbor, weight in graph.get(current_node, []):
            if neighbor not in visited:
                new_cost = cost + weight
                new_path = path + [neighbor]
                heapq.heappush(priority_queue, (new_cost, new_path))

    return (None, None) # Path not found

# --- Example Usage ---
# A weighted graph
graph_ucs = {
    'A': [('B', 2), ('C', 5)],
    'B': [('A', 2), ('C', 6), ('D', 1)],
    'C': [('A', 5), ('B', 6), ('D', 2)],
    'D': [('B', 1), ('C', 2), ('E', 8)],
    'E': [('D', 8)]
}

start_node_ucs = 'A'
goal_node_ucs = 'D'
cost, path = ucs(graph_ucs, start_node_ucs, goal_node_ucs)

if path:
    print(f"UCS Path from {start_node_ucs} to {goal_node_ucs}: {path}")
    print(f"Total Cost: {cost}")
else:
    print(f"No path found from {start_node_ucs} to {goal_node_ucs}.")
# Expected Output:
# UCS Path from A to D: ['A', 'B', 'D']
# Total Cost: 3