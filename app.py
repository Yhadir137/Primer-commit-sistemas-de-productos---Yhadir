from flask import Flask, request, jsonify

app=Flask(__name__)


productos = [
    {"id": 1, "nombre": "Laptop", "precio": 5500},
    {"id": 2, "nombre": "Mouse", "precio": 150},
    {"id": 3, "nombre": "Teclado", "precio": 250}
]

@app.route("/")
def inicio():
    return "<h1>Bienvenido al sistema de produccion</h1>"

@app.route("/acerca")
def acerca():
    return jsonify({
        "aplicacion": "Gestion de Producto",
        "version": 1.0,
        "autor": "Yhadir Ivan Arias Apaza"
    })

@app.route("/productos", methods=["GET"])
def obtener_producto():
    return jsonify(productos)

@app.route("/productos/<int:id>", methods=["GET"])
def obtener_id_producto(id):
    for p in productos:
        if p["id"] == id:
            return jsonify(p)
    return jsonify({"error": "Producto no encontrado"}), 404

@app.route("/productos", methods=["POST"])
def agregar_producto():
    nuevo_producto = {
        'id':len(productos)+1,
        'nombre':request.json.get('nombre',''),
        'precio':request.json.get('precio',False)
    }
    productos.append(nuevo_producto)
    return jsonify('producto agregado'), 201


@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    global productos
    nueva_lista = [ p for p in productos if p['id'] != id ]
    if nueva_lista == productos :
        return jsonify({'error':'Producto no encontrado'}), 404
    
    productos=nueva_lista
    return jsonify({'mensaje':'Producto eliminado correctamente'}), 200



if __name__=="__main__":
    app.run(debug=True)
