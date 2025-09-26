import networkx as nx
import matplotlib.pyplot as plt

def display_graph_from_dict(graphe):
    G = nx.DiGraph()
    for noeud, voisins in graphe.items():
        for v in voisins:
            G.add_edge(noeud, v)

    # Positions forcées
    pos = {
        'A': (-0.5, 2),   # A décalé un peu à gauche
        'B': (2, 0),      # B à droite
        'C': (1, 1),      # C au centre
        'D': (0, 0),      # D en bas gauche
        'E': (-1, 1)      # E en haut gauche
    }

    # Dessin
    nx.draw(
        G, pos,
        with_labels=True,
        node_color='lightblue',
        node_size=2000,
        font_size=12,
        arrows=True,
        arrowsize=20,
        arrowstyle='-|>'
    )

    plt.show()
