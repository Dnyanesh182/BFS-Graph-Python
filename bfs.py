# UC10 – Refactor BFS implementation using clean code practices and reusable functions

from typing import Dict, List, Set
from collections import deque


class Graph:
    """Refactored Graph with reusable BFS methods."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add undirected edge."""
        self.adj_list.setdefault(u, []).append(v)
        self.adj_list.setdefault(v, []).append(u)

    def bfs(self, start: int) -> List[int]:
        """
        Perform BFS from a starting node.

        :param start: Starting node
        :return: Traversal list
        """
        if start not in self.adj_list:
            return []

        visited: Set[int] = set()
        return self._bfs_traverse(start, visited)

    def bfs_all(self) -> List[int]:
        """
        Perform BFS for entire graph (handles disconnected graphs).

        :return: Full traversal list
        """
        visited: Set[int] = set()
        traversal: List[int] = []

        for node in self.adj_list:
            if node not in visited:
                traversal.extend(self._bfs_traverse(node, visited))

        return traversal

    def _bfs_traverse(self, start: int, visited: Set[int]) -> List[int]:
        """Reusable BFS traversal logic."""
        queue = deque([start])
        result: List[int] = []
        visited.add(start)

        while queue:
            node = queue.popleft()
            result.append(node)

            for neighbor in self.adj_list[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return result


def main() -> None:
    """Main execution function."""
    graph = Graph()

    graph.add_edge(0, 1)
    graph.add_edge(0, 2)
    graph.add_edge(3, 4)  # disconnected component

    print("Adjacency List:", graph.adj_list)

    print("BFS from node 0:", graph.bfs(0))
    print("Full BFS traversal:", graph.bfs_all())


if __name__ == "__main__":
    main()