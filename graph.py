def ajouter_noeud(graphe, noeud):
    """
    Ajoute un noeud au graphe si celui-ci n’existe pas déjà.
    """
    if noeud not in graphe:
        graphe[noeud] = []


def ajouter_arete(graphe, noeud1, noeud2):
    """
    Ajoute une arête noeud1 -> noeud2 au graphe.
    - Si l’un des noeuds n’existe pas, on lève une erreur.
    - Si l’arête existe déjà, on ne fait rien.
    """
    if noeud1 not in graphe or noeud2 not in graphe:
        raise ValueError("Un des noeuds n’existe pas dans le graphe.")

    if noeud2 not in graphe[noeud1]:
        graphe[noeud1].append(noeud2)
