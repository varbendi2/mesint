from __future__ import annotations
from abc import ABC, abstractmethod
from search import Graph, Path

class GraphSearch(ABC):
    @abstractmethod
    def search(self, graph: Graph, start: str, goal: str) -> Path:
        pass
