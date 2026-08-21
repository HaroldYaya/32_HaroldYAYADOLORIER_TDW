function mostrarMensaje() {
  alert("¡Hola! Este mensaje fue generado con JavaScript.");
}

function cambiarContenido() {
  const parrafo = document.getElementById("contenido");
  parrafo.textContent = "¡El contenido fue actualizado dinámicamente con JavaScript!";
}

function modificarEstilo() {
  const parrafo = document.getElementById("contenido");
  parrafo.style.color = "white";
  parrafo.style.backgroundColor = "#16a34a";
  parrafo.style.padding = "10px";
  parrafo.style.borderRadius = "8px";
  parrafo.style.fontWeight = "bold";
}