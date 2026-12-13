from collections import deque

capacity = (5, 7)
start = (0, 0)
goal = 4
queue = deque([(start, [start])])
visited = set()

while queue:
    (a, b), path = queue.popleft()
    if b == goal:
        print("Solution:")
        for state in path:
            print(state)
        break
    if (a, b) in visited:
        continue
    visited.add((a, b))
    states = [
        (capacity[0], b), (a, capacity[1]), (0, b), (a, 0),
        (a - min(a, capacity[1] - b), b + min(a, capacity[1] - b)),
        (a + min(b, capacity[0] - a), b - min(b, capacity[0] - a))
    ]
    for state in states:
        if state not in visited:
            queue.append((state, path + [state]))
else:
    print("Solution not found")
