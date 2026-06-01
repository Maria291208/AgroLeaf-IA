from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image

# Importa los tratamientos de cada enfermedad
from tratamientos import tratamientos

# Crea la aplicación Flask
app = Flask(__name__)

# Permite conexión entre frontend y backend
CORS(app)


# Rutas del frontend

@app.route("/")
def home():
    # Carga la página principal
    return send_from_directory("frontend", "index.html")


@app.route('/logo.png')
def logo():
    # Envía el logo
    return send_from_directory('frontend', 'logo.png')


@app.route('/style.css')
def style():
    # Envía los estilos CSS
    return send_from_directory('frontend', 'style.css')


@app.route('/script.js')
def script():
    # Envía el archivo JavaScript
    return send_from_directory('frontend', 'script.js')


# Carga el modelo entrenado

model = tf.keras.models.load_model(
    "modelo_plantas.h5"
)


# Lista de clases que reconoce la IA

class_names = [

    "Corn_Blight",
    "Corn_Common_Rust",
    "Corn_Gray_Leaf_Spot",
    "Corn_Healthy",
    "No_Plant",

    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",

    "Tomato_Bacterial_spot",
    "Tomato_Early_blight",
    "Tomato_Late_blight",
    "Tomato_Leaf_Mold",
    "Tomato_Septoria_leaf_spot",
    "Tomato_Spider_mites_Two_spotted_spider_mite",
    "Tomato__Target_Spot",
    "Tomato__Tomato_YellowLeaf__Curl_Virus",
    "Tomato__Tomato_mosaic_virus",
    "Tomato_healthy",
    "Unknown"
]


# Traducción y nivel de riesgo

nombres = {

    "Corn_Blight":
        {"cultivo": "Maíz",
         "nombre": "Tizón del maíz",
         "riesgo": "ALTO"},

    "Corn_Common_Rust":
        {"cultivo": "Maíz",
         "nombre": "Roya común",
         "riesgo": "MEDIO"},

    "Corn_Gray_Leaf_Spot":
        {"cultivo": "Maíz",
         "nombre": "Mancha gris foliar",
         "riesgo": "MEDIO"},

    "Corn_Healthy":
        {"cultivo": "Maíz",
         "nombre": "Planta saludable",
         "riesgo": "NINGUNO"},

    "Potato___Early_blight":
        {"cultivo": "Papa",
         "nombre": "Tizón temprano",
         "riesgo": "MEDIO"},

    "Potato___Late_blight":
        {"cultivo": "Papa",
         "nombre": "Tizón tardío",
         "riesgo": "ALTO"},

    "Potato___healthy":
        {"cultivo": "Papa",
         "nombre": "Planta saludable",
         "riesgo": "NINGUNO"},

    "Tomato_Bacterial_spot":
        {"cultivo": "Tomate",
         "nombre": "Mancha bacteriana",
         "riesgo": "MEDIO"},

    "Tomato_Early_blight":
        {"cultivo": "Tomate",
         "nombre": "Tizón temprano",
         "riesgo": "MEDIO"},

    "Tomato_Late_blight":
        {"cultivo": "Tomate",
         "nombre": "Tizón tardío",
         "riesgo": "ALTO"},

    "Tomato_Leaf_Mold":
        {"cultivo": "Tomate",
         "nombre": "Moho de la hoja",
         "riesgo": "MEDIO"},

    "Tomato_Septoria_leaf_spot":
        {"cultivo": "Tomate",
         "nombre": "Mancha foliar por Septoria",
         "riesgo": "MEDIO"},

    "Tomato_Spider_mites_Two_spotted_spider_mite":
        {"cultivo": "Tomate",
         "nombre": "Ácaros de dos manchas",
         "riesgo": "MEDIO"},

    "Tomato__Target_Spot":
        {"cultivo": "Tomate",
         "nombre": "Mancha objetivo",
         "riesgo": "MEDIO"},

    "Tomato__Tomato_YellowLeaf__Curl_Virus":
        {"cultivo": "Tomate",
         "nombre": "Virus del enrollamiento amarillo",
         "riesgo": "ALTO"},

    "Tomato__Tomato_mosaic_virus":
        {"cultivo": "Tomate",
         "nombre": "Virus del mosaico del tomate",
         "riesgo": "ALTO"},

    "Tomato_healthy":
        {"cultivo": "Tomate",
         "nombre": "Planta saludable",
         "riesgo": "NINGUNO"}
}


# Ruta para predicción

@app.route("/predict", methods=["POST"])
def predict():

    # Recibe la imagen enviada
    file = request.files["image"]

    # Guarda imagen temporal
    file.save("temp.jpg")

    # Carga y ajusta tamaño de imagen
    img = image.load_img(
        "temp.jpg",
        target_size=(128, 128)
    )

    # Convierte imagen a arreglo numérico
    img_array = image.img_to_array(img)

    # Normaliza valores entre 0 y 1
    img_array = img_array / 255.0

    # Agrega dimensión para la IA
    img_array = np.expand_dims(
        img_array,
        axis=0
    )

    # Realiza la predicción
    prediction = model.predict(img_array)

    # Obtiene la clase más probable
    index = np.argmax(prediction)

    clase = class_names[index]

    # Calcula porcentaje de confianza
    confianza = float(
        np.max(prediction) * 100
    )

    # Valida imágenes no reconocidas
    if clase == "Unknown" or clase == "No_Plant":

        return jsonify({

            "error": True,

            "mensaje":
            "Solo puedo analizar hojas de tomate, papa o maíz.",

            "confianza": round(confianza, 2)
        })

    # Obtiene información traducida
    info = nombres[clase]

    cultivo = info["cultivo"]
    enfermedad = info["nombre"]
    riesgo = info["riesgo"]

    # Busca tratamiento correspondiente
    tratamiento = tratamientos.get(
        clase,
        "No disponible"
    )

    # Devuelve resultado al frontend
    return jsonify({

        "error": False,

        "cultivo": cultivo,

        "enfermedad": enfermedad,

        "confianza": round(confianza, 2),

        "riesgo": riesgo,

        "tratamiento": tratamiento
    })


# Ejecuta el servidor Flask

if __name__ == "__main__":
    app.run(debug=True)