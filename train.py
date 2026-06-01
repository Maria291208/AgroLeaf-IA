import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras import layers, models
from tensorflow.keras.callbacks import EarlyStopping

# Importa herramientas para crear y entrenar la IA


# Ruta del dataset

dataset_path = "dataset/PlantVillage"


# Configuración básica

img_size = 128
batch_size = 32


# Generador y aumento de datos

datagen = ImageDataGenerator(

    # Normaliza pixeles entre 0 y 1
    rescale=1./255,

    # Reserva 20% para validación
    validation_split=0.2,

    # Genera variaciones de imágenes
    rotation_range=25,
    zoom_range=0.25,
    horizontal_flip=True,
    width_shift_range=0.15,
    height_shift_range=0.15,
    shear_range=0.15
)


# Datos para entrenamiento

train_data = datagen.flow_from_directory(

    # Lee carpetas del dataset
    dataset_path,

    # Ajusta tamaño de imágenes
    target_size=(img_size, img_size),

    # Cantidad de imágenes por lote
    batch_size=batch_size,

    # Clasificación multiclase
    class_mode='categorical',

    # Usa datos de entrenamiento
    subset='training',

    # Mezcla imágenes aleatoriamente
    shuffle=True
)

# Muestra clases detectadas
print(train_data.class_indices)


# Datos para validación

val_data = datagen.flow_from_directory(

    # Lee dataset
    dataset_path,

    # Ajusta tamaño de imágenes
    target_size=(img_size, img_size),

    # Tamaño del lote
    batch_size=batch_size,

    # Clasificación multiclase
    class_mode='categorical',

    # Usa datos de validación
    subset='validation',

    # Mantiene orden de imágenes
    shuffle=False
)


# Creación del modelo CNN

model = models.Sequential([

    # Entrada de imágenes RGB
    layers.Input(shape=(img_size, img_size, 3)),

    # Detecta patrones simples
    layers.Conv2D(32, (3,3), activation='relu'),
    layers.MaxPooling2D(2,2),

    # Detecta características medias
    layers.Conv2D(64, (3,3), activation='relu'),
    layers.MaxPooling2D(2,2),

    # Detecta detalles complejos
    layers.Conv2D(128, (3,3), activation='relu'),
    layers.MaxPooling2D(2,2),

    # Aprende patrones avanzados
    layers.Conv2D(256, (3,3), activation='relu'),
    layers.MaxPooling2D(2,2),

    # Convierte datos en vector
    layers.Flatten(),

    # Procesa características aprendidas
    layers.Dense(256, activation='relu'),

    # Reduce sobreajuste
    layers.Dropout(0.5),

    # Capa final de clasificación
    layers.Dense(
        train_data.num_classes,
        activation='softmax'
    )
])


# Configura entrenamiento

model.compile(

    # Ajusta pesos automáticamente
    optimizer='adam',

    # Calcula error de clasificación
    loss='categorical_crossentropy',

    # Mide precisión del modelo
    metrics=['accuracy']
)


# Detiene entrenamiento si no mejora

early_stop = EarlyStopping(

    # Observa precisión de validación
    monitor='val_accuracy',

    # Espera antes de detener
    patience=2,

    # Recupera mejor versión
    restore_best_weights=True
)


# Entrena la IA

history = model.fit(

    # Datos de entrenamiento
    train_data,

    # Datos de validación
    validation_data=val_data,

    # Número de épocas
    epochs=3,

    # Aplica Early Stopping
    callbacks=[early_stop]
)


# Guarda modelo entrenado

model.save("modelo_plantas.h5")

# Confirma proceso terminado
print("Modelo entrenado correctamente")