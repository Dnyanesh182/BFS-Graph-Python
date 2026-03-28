# UC8 – Compare BFS performance with DFS traversal

from typing import Dict, List, Set
from collections import deque
import time


class Graph:
    """Graph implementation for BFS and DFS comparison."""

    def __init__(self, vertices: int) -> None:
        self.adj_list: Dict[int, List[int]] = {i: [] for i in range(vertices)}

    def add_edge(self, u: int, v: int) -> None:
        self.adj_list[u].append(v)
        self.adj_list[v].append(u)

    def bfs(self, start: int) -> None:
        visited: Set[int] = set()
        queue = deque([start])
        visited.add(start)

        while queue:
            node = queue.popleft()
            for neighbor in self.adj_list[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

    def dfs(self, start: int, visited: Set[int]) -> None:
        visited.add(start)
        for neighbor in self.adj_list[start]:
            if neighbor not in visited:
                self.dfs(neighbor, visited)


def generate_graph(size: int) -> Graph:
    graph = Graph(size)
    for i in range(size - 1):
        graph.add_edge(i, i + 1)
    return graph


def compare(size: int) -> None:
    """Compare BFS vs DFS."""
    graph = generate_graph(size)

    start = time.time()
    graph.bfs(0)
    bfs_time = time.time() - start

    start = time.time()
    graph.dfs(0, set())
    dfs_time = time.time() - start

    print(f"Nodes: {size}")
    print(f"BFS Time: {bfs_time:.6f}s")
    print(f"DFS Time: {dfs_time:.6f}s")
    print("-" * 40)


def main() -> None:
    """Main execution function."""
    sizes: List[int] = [10, 100, 1000, 5000]

    print("BFS vs DFS Performance Comparison:")
    for size in sizes:
        compare(size)


if __name__ == "__main__":
    main()