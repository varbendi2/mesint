from search.graph import Path
from .graph_search import GraphSearch

class Beam(GraphSearch):
    def __init__(self, width=2):
        self.width = width

    def search(self, graph, start: str, goal: str) -> Path:
        start_node = graph.get_node(start)
        frontier = [Path([start_node])]

        while frontier:
            expansions = []
            for path in frontier:
                last = path.get_last()
                if last.name == goal:
                    return path
                for e in last.edges:
                    if path.contains(e.destination):
                        continue
                    expansions.append(path.append(e.destination))
            if not expansions:
                break
            # sort expansions by (heuristic, path string) and keep top width
            expansions.sort(key=lambda p: (getattr(p.get_last(), 'heuristic', float('inf')), str(p)))
            frontier = expansions[:self.width]
        return Path([])
