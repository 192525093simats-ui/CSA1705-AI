from collections import deque

def water_jug(x, y, target):
    queue = deque([(0, 0)])
    visited = set()

    while queue:
        a, b = queue.popleft()

        if (a, b) in visited:
            continue

        visited.add((a, b))
        print("State:", a, b)

        if a == target or b == target:
            print("Target achieved")
            return

        pour1 = min(a, y - b)
        pour2 = min(b, x - a)

        states = [
            (x, b),
            (a, y),
            (0, b),
            (a, 0),
            (a - pour1, b + pour1),
            (a + pour2, b - pour2)
        ]

        queue.extend(states)

water_jug(5, 3, 4)
