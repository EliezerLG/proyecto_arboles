class Nodo:

    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


class ArbolBinario:

    def __init__(self):
        self.raiz = None

    # =========================
    # CREAR RAIZ
    # =========================

    def crear_raiz(self, valor):

        if self.raiz is not None:
            return False

        self.raiz = Nodo(valor)
        return True

    # =========================
    # BUSCAR NODO
    # =========================

    def buscar(self, nodo, valor):

        if nodo is None:
            return None

        if nodo.valor == valor:
            return nodo

        izquierda = self.buscar(nodo.izquierdo, valor)

        if izquierda:
            return izquierda

        return self.buscar(nodo.derecho, valor)

    # =========================
    # INSERTAR NODO
    # =========================

    def insertar(self, valor_padre, valor_nuevo, lado):

        padre = self.buscar(self.raiz, valor_padre)

        if padre is None:
            return False, "Nodo padre no encontrado"

        nuevo = Nodo(valor_nuevo)

        if lado == "izquierdo":

            if padre.izquierdo is not None:
                return False, "Lado izquierdo ocupado"

            padre.izquierdo = nuevo

        else:

            if padre.derecho is not None:
                return False, "Lado derecho ocupado"

            padre.derecho = nuevo

        return True, "Nodo insertado correctamente"

    # =========================
    # CONVERTIR A DICCIONARIO
    # =========================

    def convertir_dict(self, nodo):

        if nodo is None:
            return None

        return {
            "valor": nodo.valor,
            "izquierdo": self.convertir_dict(nodo.izquierdo),
            "derecho": self.convertir_dict(nodo.derecho)
        }

    # =========================
    # LISTA DE NODOS
    # =========================

    def lista_nodos(self):

        lista = []

        def recorrer(nodo):

            if nodo:
                lista.append(nodo.valor)

                recorrer(nodo.izquierdo)
                recorrer(nodo.derecho)

        recorrer(self.raiz)

        return lista

    # =========================
    # LIMPIAR ÁRBOL
    # =========================

    def limpiar(self):
        self.raiz = None