from collections import defaultdict, deque, namedtuple
import datetime as dt
import heapq

Point = namedtuple('Point', ['x', 'y'])

#Returns a dictionary mapping grid points to their neighbors by direction,
#a list of robot starting positions, and a list of shelter locations
def construct_graph(grid: list[str]) -> tuple[dict[Point, dict[str, Point]], list[Point], list[Point]]:
    graph: dict[Point, dict[str, Point]] = defaultdict(dict)
    robots: list[Point] = []
    shelters: list[Point] = []

    for y, row in enumerate(grid[1:-1], start=1):
        for x, char in enumerate(row[1:-1], start=1):
            if char == "#":
                continue
            if char == "@":
                robots.append(Point(x,y))
            if char == "S":
                shelters.append(Point(x,y))
            if grid[y][x+1] != "#":
                graph[Point(x,y)]["E"] = Point(x+1,y)
            else:
                graph[Point(x,y)]["E"] = Point(x,y)
            if grid[y][x-1] != "#":
                graph[Point(x,y)]["W"] = Point(x-1,y)
            else:
                graph[Point(x,y)]["W"] = Point(x,y)
            if grid[y-1][x] != "#":
                graph[Point(x,y)]["N"] = Point(x,y-1)
            else:
                graph[Point(x,y)]["N"] = Point(x,y)
            if grid[y+1][x] != "#":
                graph[Point(x,y)]["S"] = Point(x,y+1)
            else:
                graph[Point(x,y)]["S"] = Point(x,y)

    return graph, robots, shelters

#Separate the grids along newlines
def split_grids(grid: list[str]) -> list[list[str]]:
    grids: list[list[str]] = []

    next_grid = []
    for row in grid:
        if row == "":
            grids.append(next_grid)
            next_grid = []
        else:
            next_grid.append(row)
    if next_grid != []:
        grids.append(next_grid)
    return grids

#Find the lengths of the shortest path from start to every reachable point in graph
def find_paths(start: Point, graph: dict[Point, dict[str, Point]]) -> dict[Point, int]:
    visited: dict[Point, int] = {}
    to_check: deque[tuple[int, Point]] = deque([(0, start)])
    while len(to_check) > 0:
        next_dist: int; next_pt: Point
        next_dist, next_pt = to_check.pop()
        if next_pt not in visited:
            visited[next_pt] = next_dist
            for neighbor in graph[next_pt].values():
                if neighbor not in visited:
                    to_check.appendleft((next_dist+1, neighbor))
    return visited

#Find total of shortest individual paths to send each robot to shelter, using BFS
def shortest_path(robots: list[Point], shelters: list[Point], graph: dict[Point, dict[str, Point]]) -> int:
    total: int = 0
    for robot, shelter in zip(robots, shelters):
        distance: int|None = find_paths(robot, graph).get(shelter, None)
        if distance is None:
            raise ValueError(f"Robot at {robot} has no path to shelter")
        total += distance
    return total

def get_heuristic_distance(points: tuple[Point, ...], heuristic_map: list[dict[Point, int]]) -> int:
    return max(submap[point] for submap, point in zip(heuristic_map, points))

#Find shortest broadcast path sending all robots to shelters via A* search
def broadcast_shortest_path(robots: tuple[Point, ...], shelters: tuple[Point, ...], graph: dict[Point, dict[str, Point]]) -> int:
    heuristic_map: list[dict[Point, int]] = [find_paths(shelter, graph) for shelter in shelters]

    open_set: list[tuple[int, tuple[Point, ...]]] = [(0, robots)]
    g_score: dict[tuple[Point, ...], int] = {robots: 0}
    iterations: int = 0
    while len(open_set) > 0:
        #iterations += 1
        #if iterations % 100000 == 0:
        #    print(f"Iterations: {iterations} - g-scored: {len(g_score)}")
        next_pt: tuple[Point, ...]
        _, next_pt = heapq.heappop(open_set)
        if next_pt == shelters:
            return g_score[shelters]

        for direction in "NSEW":
            neighbor: tuple[Point, ...] = tuple(graph[pt][direction] for pt in next_pt)
            tentative_g_score: int = g_score[next_pt] + 1
            if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                g_score[neighbor] = tentative_g_score
                heapq.heappush(open_set, (tentative_g_score+get_heuristic_distance(neighbor, heuristic_map), neighbor))
    return -1


start_time: dt.datetime = dt.datetime.now()
with open("input-10.txt") as f:
    data: list[str] = [line.strip() for line in f]

read_time: dt.datetime = dt.datetime.now()

grids: list[list[str]] = split_grids(data)
grid_data: list[tuple[dict[Point, dict[str, Point]], list[Point], list[Point]]] = []
for grid in grids:
    grid_data.append(construct_graph(grid))

setup_time: dt.datetime = dt.datetime.now()

distance_product: int = 1
for graph, robots, shelters in grid_data:
    next_length: int = shortest_path(robots, shelters, graph)
    distance_product *= next_length

print(f"Part 1: {distance_product}")
p1_time: dt.datetime = dt.datetime.now()

broadcast_distance_product: int = 1
for graph, robots, shelters in grid_data:
    broadcast_distance_product *= broadcast_shortest_path(tuple(robots), tuple(shelters), graph)
    
print(broadcast_distance_product)
p2_time: dt.datetime = dt.datetime.now()

print()
print(f" Read: {read_time - start_time}")
print(f" Setup: {setup_time - read_time}")
print(f"Part 1: {p1_time - setup_time}")
print(f"Part 2: {p2_time - p1_time}")
print(f" Total: {p2_time - start_time}")