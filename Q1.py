from heapq import heappush, heappop

start = tuple(map(int, input("Enter initial state (0 for blank): ").split()))
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def heuristic(state):
    distance = 0
    for i, value in enumerate(state):
        if value != 0:
            target = value - 1
            distance += abs(i // 3 - target // 3) + abs(i % 3 - target % 3)
    return distance

def neighbours(state):
    index = state.index(0)
    r, c = divmod(index, 3)
    moves = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            ni = nr * 3 + nc
            new_state = list(state)
            new_state[index], new_state[ni] = new_state[ni], new_state[index]
            moves.append(tuple(new_state))
    return moves

pq = []
heappush(pq, (heuristic(start), 0, start, [start]))
visited = set()

while pq:
    f, cost, state, path = heappop(pq)
    if state == goal:
        print("Solution steps:")
        for item in path:
            print(item[0:3])
            print(item[3:6])
            print(item[6:9])
            print()
        break
    if state in visited:
        continue
    visited.add(state)
    for nxt in neighbours(state):
        if nxt not in visited:
            new_cost = cost + 1
            heappush(pq, (new_cost + heuristic(nxt), new_cost, nxt, path + [nxt]))
else:
    print("Solution not found")
