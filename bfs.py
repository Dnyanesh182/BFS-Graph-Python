# UC6 – Find shortest path in unweighted graph using BFS

from typing import Dict, List, Optional
from collections import deque


class Graph:
    """Graph implementation to find shortest path using BFS."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add edge (undirected)."""
        self.adj_list.setdefault(u, []).append(v)
        self.adj_list.setdefault(v, []).append(u)

    def shortest_path(self, start: int, target: int) -> Optional[List[int]]:
        """
        Find shortest path using BFS.

        :param start: Source node
        :param target: Destination node
        :return: Path list or None
        """
        if start not in self.adj_list or target not in self.adj_list:
            return None

        queue = deque([start])
        visited = set([start])
        parent: Dict[int, int] = {}

        while queue:
            node = queue.popleft()

            if node == target:
                return self._reconstruct_path(parent, start, target)

            for neighbor in self.adj_list[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = node
                    queue.append(neighbor)

        return None

    @staticmethod
    def _reconstruct_path(parent: Dict[int, int], start: int, target: int) -> List[int]:
        """Reconstruct path from parent map."""
        path: List[int] = [target]

        while target != start:
            target = parent[target]
            path.append(target)

        path.reverse()
        return path


def main() -> None:
    """Main execution function."""
    graph = Graph()

    graph.add_edge(0, 1)
    graph.add_edge(0, 2)
    graph.add_edge(1, 3)
    graph.add_edge(2, 4)
    graph.add_edge(3, 5)

    print("Adjacency List:", graph.adj_list)

    path = graph.shortest_path(0, 5)

    if path:
        print("Shortest Path:", path)
    else:
        print("No path found")


if __name__ == "__main__":
    main()