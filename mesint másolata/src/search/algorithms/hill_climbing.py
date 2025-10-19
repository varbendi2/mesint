from .graph_search import GraphSearch
from search.graph import Path

class HillClimbing(GraphSearch):
    def search(self, graph, start: str, goal: str) -> Path:
        current = graph.get_node(start)
        path = Path([current])
        visited = set([current.name])

        while current.name != goal:
            # consider only direct neighbors (edges from current)
            candidates = [e.destination for e in current.edges if e.destination.name not in visited]
            if not candidates:
                break
            # choose neighbor with lowest heuristic (greedy)
            next_node = min(candidates, key=lambda n: getattr(n, 'heuristic', float('inf')))
            # move to the best unvisited neighbor (allow non-improving moves if necessary)
            path = path.append(next_node)
            visited.add(next_node.name)
            current = next_node
        return path
