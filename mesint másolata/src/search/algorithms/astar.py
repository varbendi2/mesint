from .graph_search import GraphSearch
from search.graph import Path
import heapq, itertools

class AStar(GraphSearch):
    def _heuristics_consistent(self, graph):
        # check for every edge u->v: h(u) <= w + h(v)
        for node in graph.nodes.values():
            hu = getattr(node, 'heuristic', None)
            if hu is None:
                continue
            for e in node.edges:
                hv = getattr(e.target, 'heuristic', getattr(e, 'destination', None) and getattr(e.target, 'heuristic', None))
                # hv fallback: try e.target. If missing, use 0
                hv = getattr(e.target, 'heuristic', 0)
                if hu > e.weight + hv:
                    return False
        return True

    def search(self, graph, start: str, goal: str) -> Path:
        # decide variant based on consistency of heuristics
        consistent = self._heuristics_consistent(graph)
        if consistent:
            return self._search_reopen(graph, start, goal)
        else:
            return self._search_generation_closed(graph, start, goal)

    def _search_reopen(self, graph, start: str, goal: str) -> Path:
        # Standard A* that allows reopening if a better g is found (optimal)
        start_node = graph.get_node(start)
        goal_node = graph.get_node(goal)
        counter = itertools.count()
        open_heap = []
        start_path = Path([start_node])
        start_g = 0
        start_f = start_g + getattr(start_node, 'heuristic', 0)
        heapq.heappush(open_heap, (start_f, start_g, next(counter), start_path))
        best_g = {start_node.name: 0}
        while open_heap:
            f, g, _, path = heapq.heappop(open_heap)
            last = path.get_last()
            if last.name == goal_node.name:
                return path
            for e in last.edges:
                neighbor = e.destination if hasattr(e, 'destination') else e.target
                new_g = g + e.weight
                prev = best_g.get(neighbor.name)
                if prev is None or new_g < prev:
                    best_g[neighbor.name] = new_g
                    new_path = path.append(neighbor)
                    new_f = new_g + getattr(neighbor, 'heuristic', 0)
                    heapq.heappush(open_heap, (new_f, new_g, next(counter), new_path))
        return Path([])

    def _search_generation_closed(self, graph, start: str, goal: str) -> Path:
        # Variant that marks nodes when generated and does not reopen them
        start_node = graph.get_node(start)
        goal_node = graph.get_node(goal)
        counter = itertools.count()
        open_heap = []
        start_path = Path([start_node])
        start_g = 0
        start_f = start_g + getattr(start_node, 'heuristic', 0)
        heapq.heappush(open_heap, (start_f, start_g, next(counter), start_path))
        seen = set([start_node.name])
        while open_heap:
            f, g, _, path = heapq.heappop(open_heap)
            last = path.get_last()
            if last.name == goal_node.name:
                return path
            for e in last.edges:
                neighbor = e.destination if hasattr(e, 'destination') else e.target
                if neighbor.name in seen:
                    continue
                new_g = g + e.weight
                seen.add(neighbor.name)
                new_path = path.append(neighbor)
                new_f = new_g + getattr(neighbor, 'heuristic', 0)
                heapq.heappush(open_heap, (new_f, new_g, next(counter), new_path))
        return Path([])
