import random
import sys
from heap_dijkstra import SIZE, parent, left_child, right_child, is_valid_heap, heap_push, heap_pop, CELLS, UP, RIGHT, DOWN, LEFT, SAMPLE_WALLS, neighbor, dijkstra, build_path
failures = 0
def check(condition, message):
    global failures
    if not condition:
        print("FAILED:", message)
        failures += 1
check(parent(1) == 0, "parent of 1 is 0")
check(parent(2) == 0, "parent of 2 is 0")
check(parent(4) == 1, "parent of 4 is 1")
check(parent(5) == 2, "parent of 5 is 2")
check(left_child(1) == 3, "left child of 1 is 3")
check(right_child(1) == 4, "right child of 1 is 4")
check(left_child(2) == 5, "left child of 2 is 5")
for i in range(100):
    check(parent(left_child(i)) == i, f"left child of {i} leads back")
    check(parent(right_child(i)) == i, f"right child of {i} leads back")
good = [(3, 0), (5, 1), (4, 2), (9, 3), (7, 4), (8, 5)]
check(is_valid_heap(good), "paper example is a valid heap")
check(is_valid_heap([]), "empty heap is valid")
check(is_valid_heap([(7, 0)]), "one entry is valid")
bad_bottom = [(3, 0), (5, 1), (8, 2), (9, 3), (7, 4), (4, 5)]
check(not is_valid_heap(bad_bottom), "4 below 8 is caught")
bad_deep = [(3, 0), (5, 1), (4, 2), (1, 3)]
check(not is_valid_heap(bad_deep), "1 below 5 is caught")
bad_top = [(6, 0), (5, 1), (7, 2)]
check(not is_valid_heap(bad_top), "5 below 6 is caught")
heap = list(good)
heap_push(heap, 2, 6)
check(heap == [(2, 6), (5, 1), (3, 0), (9, 3), (7, 4), (8, 5), (4, 2)],
      "pushing 2 follows the paper trace")
heap = list(good)
heap_push(heap, 10, 6)
check(heap == good + [(10, 6)], "pushing 10 stays at the end")
heap = []
heap_push(heap, 5, 0)
check(heap == [(5, 0)], "push into an empty heap")
check(good == [(3, 0), (5, 1), (4, 2), (9, 3), (7, 4), (8, 5)], "good was not changed")
random.seed(1)
for trial in range(200):
    heap = []
    pushed = []
    for n in range(random.randint(1, 50)):
        cost = random.randint(0, 20)
        heap_push(heap, cost, n)
        pushed.append((cost, n))
        check(is_valid_heap(heap), f"trial {trial}: valid after push {n}")
    check(len(heap) == len(pushed), f"trial {trial}: nothing lost or added")
    check(sorted(heap) == sorted(pushed), f"trial {trial}: same entries")
    check(heap[0] == min(pushed), f"trial {trial}: smallest is on top")
heap = [(2, 6), (5, 1), (3, 0), (9, 3), (7, 4), (8, 5), (4, 2)]
top = heap_pop(heap)
check(top == (2, 6), "pop returns the 2")
check(heap == good, "popping the 2 undoes the push")
heap = list(good)
check(heap_pop(heap) == (3, 0), "first pop from good is 3")
check(heap == [(4, 2), (5, 1), (8, 5), (9, 3), (7, 4)], "8 sinks to the right")
check(heap_pop(heap) == (4, 2), "second pop is 4")
check(heap == [(5, 1), (7, 4), (8, 5), (9, 3)], "7 sinks to the left")
heap = [(7, 0)]
check(heap_pop(heap) == (7, 0), "pop the only entry")
check(heap == [], "heap is empty afterwards")
try:
    heap_pop([])
    check(False, "popping an empty heap should raise IndexError")
except IndexError:
    pass
random.seed(2)
for trial in range(200):
    heap = []
    pushed = []
    for n in range(random.randint(1, 50)):
        cost = random.randint(0, 20)
        heap_push(heap, cost, n)
        pushed.append((cost, n))
    popped = []
    while len(heap) > 0:
        popped.append(heap_pop(heap))
        check(is_valid_heap(heap), f"trial {trial}: valid after pop {len(popped)}")
    check(popped == sorted(pushed), f"trial {trial}: pops come out in order")
random.seed(3)
for trial in range(200):
    heap = []
    reference = []
    for step in range(100):
        if len(reference) == 0 or random.random() < 0.6:
            entry = (random.randint(0, 20), step)
            heap_push(heap, entry[0], entry[1])
            reference.append(entry)
        else:
            expected = min(reference)
            reference.remove(expected)
            check(heap_pop(heap) == expected, f"trial {trial}, step {step}: mixed pop")
        check(is_valid_heap(heap), f"trial {trial}, step {step}: valid")
    check(sorted(heap) == sorted(reference), f"trial {trial}: same entries at the end")





check(neighbor(0, UP) is None, "nothing above cell 0")
check(neighbor(0, LEFT) is None, "nothing left of cell 0")
check(neighbor(0, RIGHT) == 1, "cell 1 is right of cell 0")
check(neighbor(0, DOWN) == 4, "cell 4 is below cell 0")
check(neighbor(5, UP) == 1, "cell 1 is above cell 5")
check(neighbor(5, LEFT) == 4, "cell 4 is left of cell 5")
check(neighbor(3, RIGHT) is None, "nothing right of cell 3")
check(neighbor(15, DOWN) is None, "nothing below cell 15")
for cell in range(CELLS):
    for direction in range(4):
        other = neighbor(cell, direction)
        if other is None:
            check(SAMPLE_WALLS[cell][direction] == 1,
                  f"cell {cell} has an outside wall on side {direction}")
        else:
            opposite = (direction + 2) % 4
            check(SAMPLE_WALLS[cell][direction] == SAMPLE_WALLS[other][opposite],
                  f"wall between {cell} and {other} matches")
total, previous = dijkstra(SAMPLE_WALLS, 0, 15)
check(total == 8, "0 to 15 is 8 moves")
check(previous[0] is None, "the start has no previous cell")
check(previous[15] == 11, "15 was reached from 11")
check(dijkstra(SAMPLE_WALLS, 15, 0)[0] == 8, "15 to 0 is also 8 moves")
check(dijkstra(SAMPLE_WALLS, 0, 3)[0] == 3, "0 to 3 is 3 moves")
check(dijkstra(SAMPLE_WALLS, 0, 9)[0] == 7, "0 to 9 is 7 moves")
check(dijkstra(SAMPLE_WALLS, 0, 0)[0] == 0, "0 to 0 is 0 moves")
check(dijkstra(SAMPLE_WALLS, -1, 15)[0] is None, "start -1 is rejected")
check(dijkstra(SAMPLE_WALLS, 0, CELLS)[0] is None, "goal 16 is rejected")
walls = [list(row) for row in SAMPLE_WALLS]
walls[0][RIGHT] = walls[1][LEFT] = 1
walls[0][DOWN] = walls[4][UP] = 1
check(dijkstra(walls, 0, 15)[0] is None, "no route when cell 0 is boxed in")
check(SAMPLE_WALLS[0] == [1, 0, 0, 1], "SAMPLE_WALLS was not changed")
open_walls = []
for cell in range(CELLS):
    row, col = cell // SIZE, cell % SIZE
    open_walls.append([int(row == 0), int(col == SIZE - 1),
                       int(row == SIZE - 1), int(col == 0)])
check(dijkstra(open_walls, 0, 15)[0] == 6, "open maze: 0 to 15 is 6 moves")


def is_legal_path(walls, path, start, goal):
    if len(path) == 0 or path[0] != start or path[-1] != goal:
        return False
    for i in range(1, len(path)):
        here = path[i - 1]
        there = path[i]
        step_ok = False
        for direction in range(4):
            if neighbor(here, direction) == there and walls[here][direction] == 0:
                step_ok = True
        if not step_ok:
            return False
    return True


check(is_legal_path(SAMPLE_WALLS, [0, 1, 2], 0, 2), "0 1 2 is a legal path")
check(not is_legal_path(SAMPLE_WALLS, [0, 1, 5], 0, 5), "1 to 5 goes through a wall")
check(not is_legal_path(SAMPLE_WALLS, [0, 2], 0, 2), "0 to 2 skips a cell")
check(not is_legal_path(SAMPLE_WALLS, [3, 7], 0, 7), "3 7 does not start at start")
check(not is_legal_path(SAMPLE_WALLS, [], 0, 0), "an empty path is not legal")
total, previousCells = dijkstra(SAMPLE_WALLS, 0, 15)
path = build_path(previousCells, 0, 15)
check(path == [0, 4, 8, 12, 13, 14, 10, 11, 15], "0 to 15 follows the expected route")
check(len(path) - 1 == total, "moves in the path match the cost")
total, previousCells = dijkstra(SAMPLE_WALLS, 15, 0)
check(build_path(previousCells, 15, 0) == [15, 11, 10, 14, 13, 12, 8, 4, 0],
      "15 to 0 is the same route backwards")

total, previousCells = dijkstra(SAMPLE_WALLS, 0, 9)
check(build_path(previousCells, 0, 9) == [0, 1, 2, 3, 7, 6, 5, 9], "0 to 9 goes round the top")

total, previousCells = dijkstra(SAMPLE_WALLS, 0, 0)
check(build_path(previousCells, 0, 0) == [0], "0 to 0 is just [0]")
total, previousCells = dijkstra(walls, 0, 15)
check(total is None, "boxed in: no route")
check(build_path(previousCells, 0, 15) == [], "boxed in: empty path")
for maze_name, maze in [("sample", SAMPLE_WALLS), ("open", open_walls)]:
    for start in range(CELLS):
        for goal in range(CELLS):
            total, previousCells = dijkstra(maze, start, goal)
            check(total is not None, f"{maze_name} {start} to {goal}: route exists")
            if total is None:
                continue
            path = build_path(previousCells, start, goal)
            check(is_legal_path(maze, path, start, goal), f"{maze_name} {start} to {goal}: legal path")
            check(len(path) - 1 == total, f"{maze_name} {start} to {goal}: length matches cost")
            check(total == dijkstra(maze, goal, start)[0],
                  f"{maze_name} {start} to {goal}: same cost both ways")







def walls_agree(maze):
    for cell in range(CELLS):
        for direction in range(4):
            other = neighbor(cell, direction)
            if other is None:
                if maze[cell][direction] != 1:
                    return False
            elif maze[cell][direction] != maze[other][(direction + 2) % 4]:
                return False
    return True


def random_maze(wall_chance):
    maze = []
    for cell in range(CELLS):
        row, col = cell // SIZE, cell % SIZE
        maze.append([int(row == 0), int(col == SIZE - 1),
                     int(row == SIZE - 1), int(col == 0)])
    for cell in range(CELLS):
        right = neighbor(cell, RIGHT)
        if right is not None and random.random() < wall_chance:
            maze[cell][RIGHT] = maze[right][LEFT] = 1
        below = neighbor(cell, DOWN)
        if below is not None and random.random() < wall_chance:
            maze[cell][DOWN] = maze[below][UP] = 1
    return maze


def slow_dijkstra(walls, start, goal):
    cost = [float("inf")] * CELLS
    done = [False] * CELLS
    cost[start] = 0
    while True:
        current = None
        for cell in range(CELLS):
            if not done[cell] and (current is None or cost[cell] < cost[current]):
                current = cell
        if current is None or cost[current] == float("inf"):
            return None
        done[current] = True
        if current == goal:
            return cost[current]
        for direction in range(4):
            next_cell = neighbor(current, direction)
            if walls[current][direction] == 0 and next_cell is not None:
                cost[next_cell] = min(cost[next_cell], cost[current] + 1)


random.seed(4)
no_route_trials = 0
for trial in range(500):
    maze = random_maze(random.random() * 0.6)
    start = random.randrange(CELLS)
    goal = random.randrange(CELLS)
    check(walls_agree(maze), f"trial {trial}: random maze walls agree")

    expected = slow_dijkstra(maze, start, goal)
    total, previousCells = dijkstra(maze, start, goal)
    check(total == expected, f"trial {trial}: cost {total} should be {expected}")

    path = build_path(previousCells, start, goal)
    if expected is None:
        no_route_trials += 1
        check(path == [], f"trial {trial}: no route gives an empty path")
    else:
        check(is_legal_path(maze, path, start, goal), f"trial {trial}: legal path")
        check(len(path) - 1 == total, f"trial {trial}: length matches cost")

check(no_route_trials > 0, "some random mazes had no route")
check(no_route_trials < 500, "some random mazes had a route")






if failures == 0:
    print("All checks passed.")
else:
    print(failures, "check(s) failed.")
    sys.exit(1)