// main.js
// Validación del lado del cliente (JavaScript) para el formulario del
// módulo de imágenes. No reemplaza la validación en el servidor: es una
// primera capa que mejora la experiencia del usuario.

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("uploadForm");
  const nombre = document.getElementById("nombre");
  const correo = document.getElementById("correo");
  const descripcion = document.getElementById("descripcion");
  const imagen = document.getElementById("imagen");
  const preview = document.getElementById("preview");

  const MAX_SIZE_MB = 5;
  const ALLOWED_TYPES = ["image/png", "image/jpeg", "image/webp"];

  function showError(inputId, message) {
    document.getElementById(`error-${inputId}`).textContent = message;
  }

  function clearError(inputId) {
    document.getElementById(`error-${inputId}`).textContent = "";
  }

  function validarNombre() {
    if (nombre.value.trim().length < 3) {
      showError("nombre", "El nombre debe tener al menos 3 caracteres.");
      return false;
    }
    clearError("nombre");
    return true;
  }

  function validarCorreo() {
    const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!regex.test(correo.value.trim())) {
      showError("correo", "Ingresa un correo electrónico válido.");
      return false;
    }
    clearError("correo");
    return true;
  }

  function validarDescripcion() {
    if (descripcion.value.trim().length < 5) {
      showError("descripcion", "La descripción debe tener al menos 5 caracteres.");
      return false;
    }
    clearError("descripcion");
    return true;
  }

  function validarImagen() {
    const file = imagen.files[0];

    if (!file) {
      showError("imagen", "Debes seleccionar una imagen.");
      preview.style.display = "none";
      return false;
    }

    if (!ALLOWED_TYPES.includes(file.type)) {
      showError("imagen", "Formato no permitido. Usa PNG, JPG o WEBP.");
      preview.style.display = "none";
      return false;
    }

    const sizeMB = file.size / (1024 * 1024);
    if (sizeMB > MAX_SIZE_MB) {
      showError("imagen", `La imagen supera el límite de ${MAX_SIZE_MB}MB.`);
      preview.style.display = "none";
      return false;
    }

    clearError("imagen");

    // Vista previa de la imagen seleccionada
    const reader = new FileReader();
    reader.onload = (e) => {
      preview.src = e.target.result;
      preview.style.display = "block";
    };
    reader.readAsDataURL(file);

    return true;
  }

  // Validación en tiempo real
  nombre.addEventListener("input", validarNombre);
  correo.addEventListener("input", validarCorreo);
  descripcion.addEventListener("input", validarDescripcion);
  imagen.addEventListener("change", validarImagen);

  // Validación al enviar el formulario
  form.addEventListener("submit", (e) => {
    const nombreOk = validarNombre();
    const correoOk = validarCorreo();
    const descripcionOk = validarDescripcion();
    const imagenOk = validarImagen();

    if (!(nombreOk && correoOk && descripcionOk && imagenOk)) {
      e.preventDefault();
    }
  });
});
