from flask import Flask, jsonify, request

# Modulo actual
app = Flask(__name__)


# Tareas guardadas en memoria local

tasks = {
    
    1: {"id": 1, "title": "Tarea 1", "Description": "Descripcion de la tarea 1", "Completed": False},

}

# contador para IDs de las nuevas tareas

next_id = 2

##### Rutas #####

# Home Screen
@app.route('/')
def home():
    return "¡Bienvenido a la API de tareas!"

# (GET) Obtener todas las tareas

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(list(tasks.values()))

# (GET) Obtener una tarea especifica

@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_specific_task(task_id):
    
    if task_id not in tasks:
        return jsonify({"error": "Tarea no encontrada."}), 404
    
    return jsonify(tasks[task_id])

# (PUT) Actualizar una tarea

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
 
    if task_id not in tasks:
        return jsonify({"error": "Tarea no encontrada."}), 404
    
    if not request.json:
        return jsonify({"error": "No se recibio ningun JSON."})
    
    # Obtencion de los datos a actualizar
    
    data = request.json
    task = tasks[task_id]
    
    # Actualizacion de los datos
    
    task['title'] = data.get('title', task['title'])
    task['description'] = data.get('description', task['description'])
    task['completed'] = data.get('completed', task['completed'])
    
    return jsonify(task)

# (DELETE) Eliminar una tarea

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    
    if task_id not in tasks:
        return jsonify({"error": "Tarea no encontrada."}), 404
    
    del tasks[task_id]

    return jsonify({"message": "Tarea eliminada exitosamente."})

        

# (POST) crear una nueva tarea

@app.route('/tasks', methods=['POST'])
def create_task():
    global next_id
    
    # Validacion y Manejo de errores
    
    if not request.json:
        return jsonify({"error": "No se recibio ningun JSON."})
    
    if "title" not in request.json:
        return jsonify({"error": "El campo 'title' es requerido."})
    
    if "description" not in request.json:
        return jsonify({"error": "El campo 'description' es requerido."})
    
    # Obtencion del titulo y la descripcion del JSON enviado
    
    titulo = request.json["title"]
    descripcion = request.json["description"]
    
    # Creacion de la nueva tarea
    
    new_task = {
        
        "id": next_id,
        "title": titulo,
        "description": descripcion,
        "completed": False
        
    }
    
    tasks[next_id] = new_task
    next_id += 1
    
    return jsonify(new_task), 201


# ejecucion necesaria para el servidor y el script

if __name__ == '__main__':
    app.run(debug=True)   # Reinicio del servidor con cada cambio
    
