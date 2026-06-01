import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
from tratamientos import tratamientos

# Importa librerías y tratamientos


# Carga el modelo entrenado

model = tf.keras.models.load_model(
    "modelo_plantas.h5"
)


# Lista de clases reconocidas

class_names = [

    "Corn_Blight",
    "Corn_Common_Rust",
    "Corn_Gray_Leaf_Spot",
    "Corn_Healthy",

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


# Traduce nombres al español

nombres = {

    "Corn_Blight": ("Maíz", "Tizón del maíz"),
    "Corn_Common_Rust": ("Maíz", "Roya común"),
    "Corn_Gray_Leaf_Spot": ("Maíz", "Mancha gris foliar"),
    "Corn_Healthy": ("Maíz", "Planta saludable"),

    "Potato___Early_blight": ("Papa", "Tizón temprano"),
    "Potato___Late_blight": ("Papa", "Tizón tardío"),
    "Potato___healthy": ("Papa", "Planta saludable"),

    "Tomato_Bacterial_spot": ("Tomate", "Mancha bacteriana"),
    "Tomato_Early_blight": ("Tomate", "Tizón temprano"),
    "Tomato_Late_blight": ("Tomate", "Tizón tardío"),
    "Tomato_Leaf_Mold": ("Tomate", "Moho de la hoja"),
    "Tomato_Septoria_leaf_spot": ("Tomate", "Mancha foliar por Septoria"),
    "Tomato_Spider_mites_Two_spotted_spider_mite": ("Tomate", "Ácaros de dos manchas"),
    "Tomato__Target_Spot": ("Tomate", "Mancha objetivo"),
    "Tomato__Tomato_YellowLeaf__Curl_Virus": ("Tomate", "Virus del enrollamiento amarillo"),
    "Tomato__Tomato_mosaic_virus": ("Tomate", "Virus del mosaico del tomate"),
    "Tomato_healthy": ("Tomate", "Planta saludable")
}


# Ruta de imagen a analizar

img_path = "test3.jpg"


# Carga y ajusta imagen

img = image.load_img(
    img_path,
    target_size=(128, 128)
)

# Convierte imagen a arreglo

img_array = image.img_to_array(img)

# Normaliza valores de pixeles

img_array = img_array / 255.0

# Agrega dimensión para la IA

img_array = np.expand_dims(
    img_array,
    axis=0
)


# Realiza predicción

prediction = model.predict(img_array)

# Obtiene clase con mayor probabilidad

index = np.argmax(prediction)

clase = class_names[index]

# Calcula confianza del modelo

confianza = np.max(prediction) * 100

# Obtiene cultivo y enfermedad

cultivo, enfermedad = nombres[clase]

# Busca tratamiento recomendado

tratamiento = tratamientos.get(
    clase,
    "No disponible"
)


# Muestra resultado final

print("\nDIAGNÓSTICO AGRÍCOLA\n")

print(f"Cultivo: {cultivo}")

print(f"\nEnfermedad: {enfermedad}")

print(f"\nConfianza: {confianza:.2f}%")

print("\nRecomendaciones:")
print(tratamiento)