import os
import shutil

unknown_path = "dataset/PlantVillage/Unknown"

# Extensiones válidas
extensiones = ('.jpg', '.jpeg', '.png', '.webp')

movidas = 0

for carpeta, subcarpetas, archivos in os.walk(unknown_path):

    # evitar mover archivos ya en Unknown raíz
    if carpeta == unknown_path:
        continue

    for archivo in archivos:

        if archivo.lower().endswith(extensiones):

            origen = os.path.join(carpeta, archivo)

            # evitar nombres repetidos
            nuevo_nombre = f"{movidas}_{archivo}"

            destino = os.path.join(
                unknown_path,
                nuevo_nombre
            )

            shutil.move(origen, destino)

            movidas += 1

print(f"Imágenes movidas: {movidas}")

print("Proceso terminado.")