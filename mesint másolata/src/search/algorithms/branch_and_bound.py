from .graph_search import GraphSearch
from search.graph import Path
from queue import PriorityQueue
import itertools

class BranchAndBound(GraphSearch):
    def __init__(self, use_extended_list = False, use_heuristic = False):
        super().__init__()
        self.use_extended_list = use_extended_list
        self.use_heuristic = use_heuristic

    def search(self, graph, start: str, goal: str) -> Path:
        start_node = graph.get_node(start)
        counter = itertools.count()
        pq = PriorityQueue()
        start_path = Path([start_node])
        pq.put((self._priority(start_path), next(counter), start_path))
        extended = {}
        while not pq.empty():
            priority, _, path = pq.get()
            last = path.get_last()
            if last.name == goal:
                return path
            if self.use_extended_list:
                prev_cost = extended.get(last.name)
                if prev_cost is not None and prev_cost <= path.length:
                    continue
                extended[last.name] = path.length
            for e in last.edges:
                if path.contains(e.destination):
                    continue
                new_path = path.append(e.destination)
                pq.put((self._priority(new_path), next(counter), new_path))
        return Path([])

    def _priority(self, path: Path):
        """Return a priority tuple. Lower tuples are popped first.
        Conventions used:
          - A* (use_extended_list=True, use_heuristic=True): (f = g + h, g, path_str)
          - Branch-and-bound with heuristic but without extended list: (f = g + h, g, path_str)
          - Branch-and-bound without heuristic: (g, path_str)
        """
        last = path.get_last()
        path_str = str(path)
        g = path.length
        h = getattr(last, "heuristic", 0)
        if self.use_heuristic and hasattr(last, "heuristic"):
            # use f = g + h as main key, tie-break on g then path_str
            return (g + h, g, path_str)
        else:
            return (g, path_str)
