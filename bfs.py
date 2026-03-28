# UC1 – Implement BFS traversal on a graph using queue (adjacency list)

from typing import Dict, List
from collections import deque


class Graph:
    """Graph implementation using adjacency list."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add edge to graph (undirected)."""
        if u not in self.adj_list:
            self.adj_list[u] = []
        if v not in self.adj_list:
            self.adj_list[v] = []

        self.adj_list[u].append(v)
        self.adj_list[v].append(u)

    def bfs(self, start: int) -> List[int]:
        """
        Perform BFS traversal from start node.

        :param start: Starting node
        :return: BFS traversal order
        """
        if start not in self.adj_list:
            return []

        visited = set()
        queue = deque([start])
        traversal: List[int] = []

        visited.add(start)

        while queue:
            node = queue.popleft()
            traversal.append(node)

            for neighbor in self.adj_list[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return traversal


def main() -> None:
    """Main execution function."""
    graph = Graph()

    # Creating graph
    graph.add_edge(0, 1)
    graph.add_edge(0, 2)
    graph.add_edge(1, 3)
    graph.add_edge(1, 4)
    graph.add_edge(2, 5)

    print("Adjacency List:", graph.adj_list)

    traversal = graph.bfs(0)

    print("BFS Traversal:", traversal)


if __name__ == "__main__":
    main()