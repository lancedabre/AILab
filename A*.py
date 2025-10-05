import heapq

def a_star_search(graph, start, goal, heuristic):
    """
    Finds the shortest path from start to goal using the A* algorithm.

    Args:
        graph (dict): The weighted graph. Format: {'node': [('neighbor', cost), ...]}
        start: The starting node.
        goal: The target node.
        heuristic (dict): A dictionary of heuristic values for each node.
                          h(n) = estimated cost from n to goal.

    Returns:
        tuple: A tuple containing the path list and its total cost,
               or (None, float('inf')) if no path exists.
    """
    # Priority queue to store nodes to visit: (f_score, g_score, node)
    # f_score is the primary key for sorting.
    priority_queue = [(heuristic[start], 0, start)]
    
    # Dictionary to store the parent of each node for path reconstruction
    came_from = {}
    
    # Dictionary to store the cost from start to each node (g_score)
    g_score = {node: float('inf') for node in graph}
    g_score[start] = 0

    while priority_queue:
        # Get the node with the lowest f_score
        _, current_g, current_node = heapq.heappop(priority_queue)

        # If we've reached the goal, reconstruct and return the path
        if current_node == goal:
            path = []
            temp = current_node
            while temp in came_from:
                path.append(temp)
                temp = came_from[temp]
            path.append(start)
            return path[::-1], g_score[goal]

        # Explore neighbors
        for neighbor, weight in graph.get(current_node, []):
            # Calculate the cost to reach the neighbor through the current node
            tentative_g_score = current_g + weight

            # If this path to the neighbor is better than any previous one
            if tentative_g_score < g_score[neighbor]:
                came_from[neighbor] = current_node
                g_score[neighbor] = tentative_g_score
                f_score = tentative_g_score + heuristic[neighbor]
                heapq.heappush(priority_queue, (f_score, tentative_g_score, neighbor))
    
    # If the loop finishes, the goal was not reachable
    return None, float('inf')

# --- Example Usage ---

# 1. Define the graph (cities and driving distances)
graph = {
    'Mumbai': [('Pune', 150), ('Nashik', 170)],
    'Pune': [('Mumbai', 150), ('Satara', 120), ('Ahmednagar', 125)],
    'Nashik': [('Mumbai', 170), ('Dhule', 160)],
    'Satara': [('Pune', 120), ('Kolhapur', 130)],
    'Ahmednagar': [('Pune', 125), ('Aurangabad', 115)],
    'Dhule': [('Nashik', 160), ('Nagpur', 450)],
    'Kolhapur': [('Satara', 130), ('Goa', 230)],
    'Aurangabad': [('Ahmednagar', 115), ('Nagpur', 470)],
    'Goa': [('Kolhapur', 230)],
    'Nagpur': [('Dhule', 450), ('Aurangabad', 470)]
}

# 2. Define the heuristic (straight-line distance to the goal, Nagpur)
# This heuristic must be admissible (never overestimates the actual cost).
heuristic_to_nagpur = {
    'Mumbai': 690,
    'Pune': 600,
    'Nashik': 520,
    'Satara': 650,
    'Ahmednagar': 480,
    'Dhule': 450,
    'Kolhapur': 780,
    'Aurangabad': 470,
    'Goa': 950,
    'Nagpur': 0  # Heuristic for the goal is always 0
}

# 3. Set start and goal nodes
start_node = 'Mumbai'
goal_node = 'Nagpur'

# 4. Run the A* algorithm
path, cost = a_star_search(graph, start_node, goal_node, heuristic_to_nagpur)

# 5. Print the result
if path:
    print(f"A* Path from {start_node} to {goal_node}:")
    print(" -> ".join(path))
    print(f"Total Cost: {cost} km")
else:
    print(f"No path found from {start_node} to {goal_node}.")

# Expected Output:
# A* Path from Mumbai to Nagpur:
# Mumbai -> Nashik -> Dhule -> Nagpur
# Total Cost: 780 km