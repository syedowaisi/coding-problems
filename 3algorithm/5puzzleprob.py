# Function to count the number of misplaced tiles (heuristic)
def count_misplaced_tiles(state, goal):
    misplaced = 0
    for i in range(3):
        for j in range(3):
            if state[i][j] != goal[i][j] and state[i][j] != 0:
                misplaced += 1
    return misplaced

# Function to find the position of the empty space (0)
def find_empty(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

# Function to generate possible moves from the current state
def generate_moves(state):
    moves = []
    empty_row, empty_col = find_empty(state)

    # Try moving the empty space in 4 directions (up, down, left, right)
    if empty_row > 0:  # Move up
        new_state = [row[:] for row in state]
        new_state[empty_row][empty_col], new_state[empty_row-1][empty_col] = new_state[empty_row-1][empty_col], new_state[empty_row][empty_col]
        moves.append(new_state)

    if empty_row < 2:  # Move down
        new_state = [row[:] for row in state]
        new_state[empty_row][empty_col], new_state[empty_row+1][empty_col] = new_state[empty_row+1][empty_col], new_state[empty_row][empty_col]
        moves.append(new_state)

    if empty_col > 0:  # Move left
        new_state = [row[:] for row in state]
        new_state[empty_row][empty_col], new_state[empty_row][empty_col-1] = new_state[empty_row][empty_col-1], new_state[empty_row][empty_col]
        moves.append(new_state)

    if empty_col < 2:  # Move right
        new_state = [row[:] for row in state]
        new_state[empty_row][empty_col], new_state[empty_row][empty_col+1] = new_state[empty_row][empty_col+1], new_state[empty_row][empty_col]
        moves.append(new_state)

    return moves

# Function to print a puzzle state
def print_state(state):
    for row in state:
        print(" ".join(str(x) if x != 0 else " " for x in row))
    print()

# Beam search algorithm
def beam_search(source, goal, beam_width):
    open_list = [(source, count_misplaced_tiles(source, goal))]  # List of (state, heuristic)
    parent_map = {str(source): None}  # To reconstruct the path
    steps = []  # To store intermediate steps

    step_count = 0

    while open_list:
        # Sort open_list by the heuristic and keep only the top 'beam_width' states
        for i in range(len(open_list)):
            for j in range(i + 1, len(open_list)):
                if open_list[i][1] > open_list[j][1]:
                    open_list[i], open_list[j] = open_list[j], open_list[i]
        open_list = open_list[:beam_width]

        # Track intermediate steps
        current_beam_state = [(state, h_value) for state, h_value in open_list]
        steps.append(current_beam_state)

        step_count += 1
        print(f"Step {step_count}:")
        for state, h_value in current_beam_state:
            print_state(state)
            print(f"Heuristic: {h_value}\n")

        # Check if any of the states in the open list matches the goal state
        for state, h_value in open_list:
            if state == goal:
                print(f"Goal reached with heuristic {h_value}!")
                return parent_map, state, steps

        # Expand the best states from the open list
        new_open_list = []
        for state, h_value in open_list:
            for move in generate_moves(state):
                if str(move) not in parent_map:  # Avoid visiting the same state
                    new_open_list.append((move, count_misplaced_tiles(move, goal)))
                    parent_map[str(move)] = state

        open_list = new_open_list

    return None, None, steps  # Return None if no solution is found

# Function to reconstruct the path from the parent_map
def reconstruct_path(parent_map, start, goal):
    path = []
    current_state = goal
    while current_state is not None:
        path.append(current_state)
        current_state = parent_map[str(current_state)]
    path.reverse()
    return path

# Input for source and goal states
print("Enter the source state (3x3 matrix, use 0 for empty space):")
source = []
for i in range(3):
    row = list(map(int, input().split()))
    source.append(row)

print("Enter the goal state (3x3 matrix, use 0 for empty space):")
goal = []
for i in range(3):
    row = list(map(int, input().split()))
    goal.append(row)

beam_width = int(input("Enter the beam width: "))

print("\nBeam Search Execution:\n")
parent_map, final_state, steps = beam_search(source, goal, beam_width)

if final_state:
    path = reconstruct_path(parent_map, source, final_state)
    print("\nFinal path to reach the goal state:")
    for state in path:
        print_state(state)
    print(f"Total steps: {len(path) - 1}")
else:
    print("No solution found!")