// Obtiene elementos del HTML
const imageInput = document.getElementById("imageInput");
const preview = document.getElementById("preview");

// Muestra vista previa de imagen
imageInput.addEventListener("change", () => {

    const file = imageInput.files[0];

    // Verifica si existe archivo
    if (file) {
        preview.src = URL.createObjectURL(file);
        preview.style.display = "block";
    }

});

// Función principal de análisis
async function analizarImagen() {

    const file = imageInput.files[0];

    // Valida selección de imagen
    if (!file) {
        alert("Seleccione una imagen");
        return;
    }

    // Prepara datos para enviar
    const formData = new FormData();
    formData.append("image", file);

    const resultado = document.getElementById("resultado");

    // Muestra mensaje temporal
    resultado.innerHTML = `
        <h3>Analizando imagen...</h3>
    `;

    try {

        // Envía imagen al backend
        const response = await fetch(
            "http://127.0.0.1:5000/predict",
            {
                method: "POST",
                body: formData
            }
        );

        // Convierte respuesta JSON
        const data = await response.json();

        // Valida imagen incorrecta
        if (data.error) {

            resultado.innerHTML = `
                <div class="card-diagnostico">
                    <h2>⚠ Imagen no válida</h2>
                    <p>${data.mensaje}</p>
                    <p>Confianza detectada:
                    ${data.confianza}%</p>
                </div>
            `;
            return;
        }

        // Color por defecto del riesgo
        let colorRiesgo = "#28a745";

        // Riesgo medio
        if (data.riesgo === "MEDIO") {
            colorRiesgo = "#ffc107";
        }

        // Riesgo alto
        if (data.riesgo === "ALTO") {
            colorRiesgo = "#dc3545";
        }

        // Muestra diagnóstico final
        resultado.innerHTML = `
        
        <div class="card-diagnostico">

            <h2>Diagnóstico Agrícola</h2>

            <hr>

            <div class="info-box">
                <strong>Cultivo</strong>
                ${data.cultivo}
            </div>

            <div class="info-box">
                <strong>Enfermedad Detectada</strong>
                ${data.enfermedad}
            </div>

            <div class="info-box">
                <strong>Confianza</strong>
                ${data.confianza.toFixed(2)}%
            </div>

            <div class="info-box">
                <strong>⚠ Nivel de Riesgo</strong>
                <span class="riesgo"
                style="background:${colorRiesgo}">
                    ${data.riesgo}
                </span>
            </div>

            <hr>

            <h3>Recomendaciones</h3>

            <pre>${data.tratamiento}</pre>

        </div>
        `;

    }
    catch (error) {

        // Muestra error de conexión
        console.error(error);

        resultado.innerHTML = `
            <h3>❌ Error al conectar con el servidor</h3>
        `;
    }
}