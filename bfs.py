# UC3 – Handle disconnected graph using BFS

from typing import Dict, List, Set
from collections import deque


class Graph:
    """Graph implementation supporting BFS on disconnected components."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add edge to graph (undirected)."""
        self.adj_list.setdefault(u, []).append(v)
        self.adj_list.setdefault(v, []).append(u)

    def bfs_all(self) -> List[int]:
        """
        Perform BFS traversal for all components.

        :return: Complete traversal of disconnected graph
        """
        visited: Set[int] = set()
        traversal: List[int] = []

        for node in self.adj_list:
            if node not in visited:
                self._bfs(node, visited, traversal)

        return traversal

    def _bfs(self, start: int, visited: Set[int], traversal: List[int]) -> None:
        """Helper BFS for each component."""
        queue = deque([start])
        visited.add(start)

        while queue:
            node = queue.popleft()
            traversal.append(node)

            for neighbor in self.adj_list[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)


def main() -> None:
    """Main execution function."""
    graph = Graph()

    # Component 1
    graph.add_edge(0, 1)
    graph.add_edge(1, 2)

    # Component 2
    graph.add_edge(3, 4)

    print("Adjacency List:", graph.adj_list)

    traversal = graph.bfs_all()

    print("BFS Traversal (All Components):", traversal)


if __name__ == "__main__":
    main()