# UC2 – Implement BFS traversal using iterative approach with visited tracking

from typing import Dict, List, Set
from collections import deque


class Graph:
    """Graph implementation using adjacency list."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add edge to graph (undirected)."""
        self.adj_list.setdefault(u, []).append(v)
        self.adj_list.setdefault(v, []).append(u)

    def bfs(self, start: int) -> List[int]:
        """
        Perform BFS traversal using iterative approach with visited tracking.

        :param start: Starting node
        :return: BFS traversal order
        """
        if start not in self.adj_list:
            return []

        visited: Set[int] = set()
        queue = deque([start])
        traversal: List[int] = []

        while queue:
            node = queue.popleft()

            if node not in visited:
                visited.add(node)
                traversal.append(node)

                for neighbor in self.adj_list[node]:
                    if neighbor not in visited:
                        queue.append(neighbor)

        return traversal


def main() -> None:
    """Main execution function."""
    graph = Graph()

    graph.add_edge(0, 1)
    graph.add_edge(0, 2)
    graph.add_edge(1, 3)
    graph.add_edge(2, 4)

    print("Adjacency List:", graph.adj_list)

    traversal = graph.bfs(0)

    print("BFS Traversal:", traversal)


if __name__ == "__main__":
    main()