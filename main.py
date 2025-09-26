from utils import display_graph_from_dict
from graph import ajouter_noeud, ajouter_arete

def main():
    # Définition du graphe correspondant à l’image
    graphe = {
        'A': ['B'],        # A → B
        'B': [],           # B n’a pas de sortie
        'C': ['A', 'B'],   # C → A et C → B
        'D': ['C'],        # D → C
        'E': ['C', 'D']    # E → C et E → D
    }

    # Affichage du graphe
    display_graph_from_dict(graphe)

    # Test des fonctions
    print("Ajout d’un nouveau noeud F :")
    ajouter_noeud(graphe, 'F')
    print(graphe)

    print("Ajout d’une arête F -> A :")
    ajouter_arete(graphe, 'F', 'A')
    print(graphe)

if __name__ == "__main__":
    main()
