def heap_pop(heap):
    top = heap[0]
    last = heap.pop()
    if len(heap) == 0:
        return top
    heap[0] = last
    i = 0
    while True:
        left = left_child(i)
        right = right_child(i)
        smallest = i
        if left < len(heap) and heap[left] < heap[smallest]:
            smallest = left
        if right < len(heap) and heap[right] < heap[smallest]:
            smallest = right
        if smallest == i:
            break
        heap[i], heap[smallest] = heap[smallest], heap[i]
        i = smallest
    return top
def heap_push(heap, cost, cell):
    heap.append((cost,cell))
    i = len(heap) - 1
    while i > 0:
        p = parent(i)
        if heap[p] <= heap[i]:
            break
        heap[i], heap[p] = heap[p], heap[i]
        i = p
def is_valid_heap(heap):
    for i in range(1,len(heap)):
        if heap[i] < heap[parent(i)]:
            return False
    return True
def right_child(i):
    return 2 * i + 2
def left_child(i):
    return 2 * i + 1
def parent(i):
    return (i - 1) // 2



SIZE = 4
CELLS = SIZE * SIZE
UP, RIGHT, DOWN, LEFT = 0, 1, 2, 3
ROW_CHANGE = [-1, 0, 1, 0]
COL_CHANGE = [0, 1, 0, -1]
SAMPLE_WALLS = [
    [1, 0, 0, 1],  # 0
    [1, 0, 1, 0],  # 1
    [1, 0, 1, 0],  # 2
    [1, 1, 0, 0],  # 3
    [0, 1, 0, 1],  # 4
    [1, 0, 0, 1],  # 5
    [1, 0, 1, 0],  # 6
    [0, 1, 1, 0],  # 7
    [0, 1, 0, 1],  # 8
    [0, 1, 1, 1],  # 9
    [1, 0, 0, 1],  # 10
    [1, 1, 0, 0],  # 11
    [0, 0, 1, 1],  # 12
    [1, 0, 1, 0],  # 13
    [0, 1, 1, 0],  # 14
    [0, 1, 1, 1],  # 15
]


def neighbor(cell, direction):
    row = cell // SIZE + ROW_CHANGE[direction]
    col = cell % SIZE + COL_CHANGE[direction]
    if row < 0 or row >= SIZE or col <0 or col >= SIZE:
        return None
    return row * SIZE + col



def dijkstra(walls, start, goal):
    costList = []
    for i in range(0,CELLS):
        costList.append(float("inf"))
    checkedCells = []
    for i in range(0,CELLS):
        checkedCells.append(False)
    previousCells = []
    for i in range(0,CELLS):
        previousCells.append(   None)
    if not (0 <= start < CELLS and 0 <= goal < CELLS):
        return None, previousCells
    costList[start] = 0
    heap = []
    heap_push(heap,0,start)
    while len(heap) > 0:
        current_cost, current = heap_pop(heap)
        if checkedCells[current]:
            continue
        checkedCells[current] = True
        if current == goal:
            return current_cost, previousCells
        for direction in range(4):
            if walls[current][direction] == 1:
                continue
            next_cell = neighbor(current,direction)
            if next_cell == None or checkedCells[next_cell]:
                continue
            new_cost = costList[current] + 1
            if new_cost < costList[next_cell]:
                costList[next_cell] = new_cost
                previousCells[next_cell] = current
                heap_push(heap,new_cost,next_cell)
    return None, previousCells





def build_path(previousCells, start, goal):
    path =[]
    cell = goal
    while cell is not None:
        path.append(cell)
        cell = previousCells[cell]
    path.reverse()
    if path[0] != start:
        return []
    return path






if __name__ == "__main__":
    start, goal = 0, 15
    total, previousCells = dijkstra(SAMPLE_WALLS, start, goal)
    if total is None:
        print("No route found")
    else:
        path = build_path(previousCells,start,goal)
        print("Shortest distance is:",total," moves.")
        print("Path:", " -> ".join(str(cell) for cell in path))