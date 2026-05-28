from flask import Flask, jsonify, request
from flask_cors import CORS

from arbol import ArbolBinario
from recorridos import preorden, inorden, postorden
from reconstruccion import reconstruir_arbol

app = Flask(__name__)
CORS(app)

arbol = ArbolBinario()

# =========================
# CREAR RAIZ
# =========================

@app.route('/api/tree/root', methods=['POST'])
def crear_raiz():

    datos = request.get_json()

    valor = datos['valor']

    resultado = arbol.crear_raiz(valor)

    if resultado:
        return jsonify({
            "mensaje": "Raíz creada correctamente"
        })

    return jsonify({
        "mensaje": "Ya existe una raíz"
    }), 400


# =========================
# INSERTAR NODO
# =========================

@app.route('/api/tree/insert', methods=['POST'])
def insertar():

    datos = request.get_json()

    valor_padre = datos['valorPadre']
    valor_nuevo = datos['valorNuevo']
    lado = datos['lado']

    exito, mensaje = arbol.insertar(
        valor_padre,
        valor_nuevo,
        lado
    )

    if exito:
        return jsonify({
            "mensaje": mensaje
        })

    return jsonify({
        "mensaje": mensaje
    }), 400


# =========================
# OBTENER ÁRBOL
# =========================

@app.route('/api/tree', methods=['GET'])
def obtener_arbol():

    return jsonify({
        "arbol": arbol.convertir_dict(arbol.raiz),
        "listaNodos": arbol.lista_nodos()
    })


# =========================
# RECORRIDOS
# =========================

@app.route('/api/tree/traversals', methods=['GET'])
def obtener_recorridos():

    return jsonify({
        "preorden": preorden(arbol.raiz),
        "inorden": inorden(arbol.raiz),
        "postorden": postorden(arbol.raiz)
    })


# =========================
# RECONSTRUCCIÓN
# =========================

@app.route('/api/tree/reconstruir', methods=['POST'])
def reconstruir():

    datos = request.get_json()

    pre = datos['preorden']
    ino = datos['inorden']

    nuevo_arbol = reconstruir_arbol(pre, ino)

    return jsonify({
        "mensaje": "Árbol reconstruido correctamente",
        "raiz": nuevo_arbol.valor if nuevo_arbol else None
    })


# =========================
# LIMPIAR ÁRBOL
# =========================

@app.route('/api/tree', methods=['DELETE'])
def limpiar():

    arbol.limpiar()

    return jsonify({
        "mensaje": "Árbol eliminado correctamente"
    })


if __name__ == '__main__':
    app.run(debug=True)