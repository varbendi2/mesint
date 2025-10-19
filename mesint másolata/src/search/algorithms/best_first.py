from .graph_search import GraphSearch
from search.graph import Path
from queue import PriorityQueue
import itertools

class BestFirst(GraphSearch):
    def search(self, graph, start: str, goal: str) -> Path:
        start_node = graph.get_node(start)
        counter = itertools.count()
        pq = PriorityQueue()
        start_path = Path([start_node])
        pq.put((self._priority(start_path), next(counter), start_path))
        visited = set()
        while not pq.empty():
            priority, _, path = pq.get()
            last = path.get_last()
            if last.name == goal:
                return path
            # expand children in declared order
            for e in last.edges:
                if path.contains(e.destination):
                    continue
                new_path = path.append(e.destination)
                pq.put((self._priority(new_path), next(counter), new_path))
        return Path([])

    def _priority(self, path: Path):
        last = path.get_last()
        path_str = str(path)
        h = getattr(last, "heuristic", 0)
        # greedy best-first: minimize heuristic, tie-break on path_str
        return (h, path_str)
