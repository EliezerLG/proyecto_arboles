def preorden(nodo):

    if nodo:
        return [nodo.valor] + preorden(nodo.izquierdo) + preorden(nodo.derecho)

    return []


def inorden(nodo):

    if nodo:
        return inorden(nodo.izquierdo) + [nodo.valor] + inorden(nodo.derecho)

    return []


def postorden(nodo):

    if nodo:
        return postorden(nodo.izquierdo) + postorden(nodo.derecho) + [nodo.valor]

    return []