# UC9 – Detect cycle in graph using BFS

from typing import Dict, List, Set, Tuple
from collections import deque


class Graph:
    """Graph implementation for cycle detection using BFS."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add undirected edge."""
        self.adj_list.setdefault(u, []).append(v)
        self.adj_list.setdefault(v, []).append(u)

    def has_cycle(self) -> bool:
        """Detect cycle in graph using BFS."""
        visited: Set[int] = set()

        for node in self.adj_list:
            if node not in visited:
                if self._bfs_cycle(node, visited):
                    return True
        return False

    def _bfs_cycle(self, start: int, visited: Set[int]) -> bool:
        """Helper BFS to detect cycle."""
        queue = deque([(start, -1)])  # (node, parent)
        visited.add(start)

        while queue:
            current, parent = queue.popleft()

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, current))
                elif neighbor != parent:
                    return True  # cycle detected

        return False


def main() -> None:
    """Main execution function."""
    graph = Graph()

    # Create graph with cycle
    graph.add_edge(0, 1)
    graph.add_edge(1, 2)
    graph.add_edge(2, 0)  # cycle

    print("Adjacency List:", graph.adj_list)

    if graph.has_cycle():
        print("Cycle detected in graph")
    else:
        print("No cycle detected")


if __name__ == "__main__":
    main()