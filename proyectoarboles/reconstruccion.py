from arbol import Nodo


def reconstruir_arbol(preorden, inorden):

    if not preorden or not inorden:
        return None

    raiz_valor = preorden[0]

    raiz = Nodo(raiz_valor)

    indice = inorden.index(raiz_valor)

    izquierda_inorden = inorden[:indice]
    derecha_inorden = inorden[indice + 1:]

    izquierda_preorden = preorden[1:1 + len(izquierda_inorden)]
    derecha_preorden = preorden[1 + len(izquierda_inorden):]

    raiz.izquierdo = reconstruir_arbol(
        izquierda_preorden,
        izquierda_inorden
    )

    raiz.derecho = reconstruir_arbol(
        derecha_preorden,
        derecha_inorden
    )

    return raiz