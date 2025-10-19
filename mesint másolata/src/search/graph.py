class Edge:
    """Edge connecting two nodes. Keep both `target` and `destination` names for compatibility."""
    def __init__(self, source, target, weight=1):
        self.source = source
        self.target = target
        self.destination = target  # alias
        self.weight = weight

    def __repr__(self):
        return f"{self.source.name} -({self.weight})-> {self.target.name}"


class Node:
    """Graph node / vertex."""
    def __init__(self, name):
        self.name = name
        self.edges = []
        self.heuristic = 0

    def add_edge(self, target_node, weight=1):
        self.edges.append(Edge(self, target_node, weight))

    def __repr__(self):
        return f"Node({self.name})"


class Path:
    """Immutable-ish path wrapper used by algorithms. Stores nodes in order."""
    def __init__(self, nodes=None):
        self.nodes = list(nodes) if nodes else []

    @property
    def length(self):
        """Total weight of consecutive edges along the path."""
        total = 0
        for i in range(len(self.nodes) - 1):
            src = self.nodes[i]
            dst = self.nodes[i + 1]
            found = False
            for e in src.edges:
                # accept edge.target or edge.destination
                if getattr(e, 'target', None) == dst or getattr(e, 'destination', None) == dst:
                    total += e.weight
                    found = True
                    break
            if not found:
                # If there is no explicit edge, we can't compute weight; raise to help debugging
                raise ValueError(f"No edge between {src.name} and {dst.name} while computing path length")
        return total

    def get_last(self):
        return self.nodes[-1] if self.nodes else None

    def append(self, node):
        return Path(self.nodes + [node])

    def contains(self, node):
        # allow node object or node name
        if isinstance(node, str):
            return any(n.name == node for n in self.nodes)
        return any(n is node or n.name == getattr(node, "name", None) for n in self.nodes)

    def __eq__(self, other):
        if not isinstance(other, Path):
            return False
        if len(self.nodes) != len(other.nodes):
            return False
        return all(a.name == b.name for a, b in zip(self.nodes, other.nodes))

    def __repr__(self):
        return " -> ".join(n.name for n in self.nodes)

    def __str__(self):
        # deterministic short string representation for tie-breaking
        return ''.join(n.name for n in self.nodes)


class Graph:
    def __init__(self):
        # preserve insertion order
        self.nodes = {}

    def add_node(self, node):
        self.nodes[node.name] = node

    def get_node(self, name):
        # exact match first, then case-insensitive
        if name in self.nodes:
            return self.nodes[name]
        lower = name.lower()
        for k, v in self.nodes.items():
            if k.lower() == lower:
                return v
        return None

    def add_edge(self, source, target, weight=1):
        src = self.get_node(source)
        dst = self.get_node(target)
        if src is None or dst is None:
            raise ValueError(f"Source or target node not found: {source}->{target}")
        # add undirected edge (both directions) to match tests' expectations
        src.add_edge(dst, weight)
        dst.add_edge(src, weight)

    def set_heuristics(self, heuristic_map):
        for name, val in (heuristic_map or {}).items():
            node = self.get_node(name)
            if node is not None:
                node.heuristic = val

    def __repr__(self):
        return "Graph(" + ", ".join(n.name for n in self.nodes.values()) + ")"
