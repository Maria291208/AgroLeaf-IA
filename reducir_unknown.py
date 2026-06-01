import os
import random

unknown = "dataset/PlantVillage/Unknown"

imagenes = []

for archivo in os.listdir(unknown):

    ruta = os.path.join(unknown, archivo)

    if os.path.isfile(ruta):
        imagenes.append(ruta)

print("Total:", len(imagenes))

# dejar 1000
mantener = 1200

random.shuffle(imagenes)

eliminar = imagenes[mantener:]

for img in eliminar:
    os.remove(img)

print("Quedaron 1200 imágenes")