__version__ = '0.1.0'

import networkx as nx
import enum

class Strength(enum.Enum):
    REQUIRED = 'required'
    RECOMMENDED = 'recommended'
    OPTIONAL = 'optional'

def series(*books):
    graph = nx.DiGraph()
    assert len(books) >= 2
    for a, b in zip(books[:-1], books[1:]):
        edge(graph, a, b, Strength.REQUIRED)
    return graph

def edge(graph: nx.Graph, a, b, strength: Strength):
    graph.add_edge(a, b, strength=strength)

