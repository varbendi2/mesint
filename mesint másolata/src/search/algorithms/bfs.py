from search.graph import Path
from .graph_search import GraphSearch

class BFS(GraphSearch):
    def search(self, graph, start: str, goal: str) -> Path:
        queue = [Path([graph.get_node(start)])]
        while queue:
            path = queue.pop(0)
            node = path.get_last()
            if node.name == goal:
                return path
            for e in node.edges:
                if path.contains(e.destination):
                    continue
                queue.append(path.append(e.destination))
        return Path([])
