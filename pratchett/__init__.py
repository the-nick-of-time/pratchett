__version__ = '0.1.0'

import networkx as nx
import enum
import pygraphviz
import networkx.drawing.nx_agraph


class Strength(enum.Enum):
    REQUIRED = 'solid'
    RECOMMENDED = 'dashed'
    OPTIONAL = 'dotted'


def series(*books):
    graph = nx.DiGraph()
    assert len(books) >= 2
    for a, b in zip(books[:-1], books[1:]):
        edge(graph, a, b, Strength.REQUIRED)
    return graph


def edge(graph: nx.Graph, a, b, strength: Strength):
    graph.add_edge(a, b, style=strength.value)


def load_series():
    wizards = series(*[
        "The Color of Magic",
        "The Light Fantastic",
        "Sourcery",
        "Eric",
        "The Last Continent",
        "Interesting Times",
        "Unseen Academicals",
        "The Last Hero",
    ])
    tiffany = series(*[
        "The Wee Free Men",
        "A hat full of sky",
        "I Shall Wear Midnight",
        "Wintersmith",
        "The Shepherd's Crown",
    ])
    guards = series(*[
        "Guards! Guards!",
        "Men at Arms",
        "Feet of Clay",
        "Jingo",
        "The Fifth Elephant",
        "Thud!",
        "Night Watch",
        "Snuff",
    ])
    witches = series(*[
        "Equal Rites",
        "Wyrd Sisters",
        "Witches Abroad",
        "Maskerade",
        "Lords and Ladies",
        "Carpe Jugulum",
    ])
    death = series(*[
        "Reaper Man",
        "Mort",
        "Soul Music",
        "The Hogfather",
    ])
    moist = series(*[
        "Going Postal",
        "Making Money",
        "Raising Steam",
    ])
    science = series(*[
        "The Science of Discworld",
        "The Globe",
        "Darwin's Watch",
        "Judgement Day",
    ])
    return nx.compose_all((wizards, witches, death, moist, guards, tiffany, science))


def load_singletons():
    graph = nx.DiGraph()
    graph.add_node("The Amazing Maurice and His Educated Rodents")
    graph.add_node("Pyramids")
    return graph


def load_connections():
    graph = nx.DiGraph()
    edge(graph, "Thud!", "Where's My Cow?",  Strength.REQUIRED)
    edge(graph, "The Truth", "Going Postal", Strength.RECOMMENDED)
    edge(graph, "The Light Fantastic", "Moving Pictures", Strength.RECOMMENDED)
    edge(graph, "Reaper Man", "Thief of Time", Strength.RECOMMENDED)
    edge(graph, "The Last Continent", "The Hogfather", Strength.RECOMMENDED)
    edge(graph, "Thief of Time", "Night Watch", Strength.REQUIRED)
    edge(graph, "Thief of Time", "Small Gods", Strength.OPTIONAL)
    edge(graph, "Small Gods", "Carpe Jugulum", Strength.OPTIONAL)
    edge(graph, "Carpe Jugulum", "Unseen Academicals", Strength.RECOMMENDED)
    edge(graph, "The Truth", "Monstrous Regiment", Strength.RECOMMENDED)
    edge(graph, "Men at Arms", "Monstrous Regiment", Strength.OPTIONAL)
    edge(graph, "The Hogfather", "The Science of Discworld", Strength.RECOMMENDED)
    edge(graph, "Men at Arms", "The Last Hero", Strength.REQUIRED)
    edge(graph, "The Light Fantastic", "The Last Hero", Strength.REQUIRED)
    edge(graph, "Jingo", "The Last Hero", Strength.RECOMMENDED)
    return graph


def draw(graph):
    dot = "pratchett.dot"
    networkx.drawing.nx_agraph.write_dot(graph, dot)
    pgv = pygraphviz.AGraph(filename=dot)
    pgv.draw('pratchett.svg', prog="dot")


def main():
    graph = load_series()
    graph = nx.compose(graph, load_singletons())
    graph = nx.compose(graph, load_connections())
    assert graph.number_of_nodes() == 46
    draw(graph)


if __name__ == "__main__":
    main()
