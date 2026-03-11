
from flask import Flask, request, jsonify

app = Flask(__name__)

#Get para poder verificar que la API esta funcionando, devuelve un mensaje de saludo    
@app.route('/saludo', methods=['GET'])
def saludo():
    return jsonify({
        "mensaje": "API de Calculadora funcionando"
    })

#Get para calcular el cuadrado de un numero, recibe un numero por la URL y devuelve el resultado del cuadrado de ese numero    
@app.route('/cuadrado/<int:numero>', methods=['GET'])
def cuadrado(numero):
    return jsonify({
        "numero": numero,
        "resultado": numero ** 2
    })

#Post para realizar operaciones matematicas, recibe un JSON con dos numeros y la operacion a realizar, devuelve el resultado de la operacion realizada
@app.route('/operacion', methods=['POST'])
def operacion():
    data = request.get_json(silent=True)  
    if not data:
        return jsonify({"ERROR": "Se requiere un JSON que sra valido."}), 400


    if not all(k in data for k in ('a', 'b', 'operacion')):
        return jsonify({"ERROR": "Faltann datos: se requiere 'a', 'b' y 'operacion'."}), 400

    a, b, op = data['a'], data['b'], data['operacion']


    try:
        a = float(a)
        b = float(b)
    except (ValueError, TypeError):
        return jsonify({"ERROR": "'a' y 'b' debn de ser numeros validos."}), 400

    # Operaciones
    if op == "suma":
        resultado = a + b
    elif op == "resta":
        resultado = a - b
    elif op == "multiplicacion":
        resultado = a * b
    elif op == "division":
        if b == 0:
            return jsonify({"ERROR": "No se puede dividir entre el 0."}), 400
        resultado = a / b
    else:
        return jsonify({"ERROR": "La operacion es invalida. Solo es: 'suma', 'resta', 'multiplicacion' o 'division'."}), 400

    return jsonify({"resultado": resultado})

if __name__ == '__main__':
    app.run(debug=True)