from search.graph import Path, Node
from .graph_search import GraphSearch

class DFS(GraphSearch):
    def search(self, graph, start: str, goal: str) -> Path:
        stack = [Path([graph.get_node(start)])]
        while stack:
            path = stack.pop()
            node = path.get_last()
            if node.name == goal:
                return path
            # push children in reverse order so first edge is explored first
            for e in reversed(node.edges):
                if path.contains(e.destination):
                    continue
                stack.append(path.append(e.destination))
        return Path([])
