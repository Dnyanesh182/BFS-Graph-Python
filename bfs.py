# UC4 – Count number of nodes visited during BFS traversal

from typing import Dict, List, Set, Tuple
from collections import deque


class Graph:
    """Graph implementation with BFS node counting."""

    def __init__(self) -> None:
        self.adj_list: Dict[int, List[int]] = {}

    def add_edge(self, u: int, v: int) -> None:
        """Add edge to graph (undirected)."""
        self.adj_list.setdefault(u, []).append(v)
        self.adj_list.setdefault(v, []).append(u)

    def bfs(self, start: int) -> Tuple[List[int], int]:
        """
        Perform BFS traversal and count visited nodes.

        :param start: Starting node
        :return: (traversal list, node count)
        """
        if start not in self.adj_list:
            return [], 0

        visited: Set[int] = set()
        queue = deque([start])
        traversal: List[int] = []
        count: int = 0

        visited.add(start)

        while queue:
            node = queue.popleft()
            traversal.append(node)
            count += 1

            for neighbor in self.adj_list[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return traversal, count


def main() -> None:
    """Main execution function."""
    graph = Graph()

    graph.add_edge(0, 1)
    graph.add_edge(0, 2)
    graph.add_edge(1, 3)
    graph.add_edge(2, 4)

    print("Adjacency List:", graph.adj_list)

    traversal, count = graph.bfs(0)

    print("BFS Traversal:", traversal)
    print("Total Nodes Visited:", count)


if __name__ == "__main__":
    main()