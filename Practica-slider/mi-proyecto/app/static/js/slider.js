/**
 * slider.js - Bitacora de proyecto (distinto del carrusel.js de clase)
 * - Lee las slides desde el JSON que arma Flask (routes/__init__.py).
 * - Autoplay con barra de progreso, pausa al pasar el mouse.
 * - Navegacion: flechas, dots, teclado (← →) y swipe en mobile.
 */
(function () {
  const dataEl = document.getElementById("slides-data");
  if (!dataEl) return; // por si el script se carga en otra pagina

  const AUTOPLAY_MS = 4500;
  const slides = JSON.parse(dataEl.textContent);

  const images = document.querySelectorAll(".slide-img");
  const dotsContainer = document.getElementById("dots");
  const tagEl = document.getElementById("slide-tag");
  const titleEl = document.getElementById("slide-title");
  const descEl = document.getElementById("slide-desc");
  const counterEl = document.getElementById("slide-counter");
  const liveRegion = document.getElementById("live-region");
  const progressBar = document.getElementById("progress-bar");
  const prevBtn = document.getElementById("prev-btn");
  const nextBtn = document.getElementById("next-btn");
  const sliderEl = document.getElementById("slider");

  let current = 0;
  let autoplayTimer = null;
  let progressStart = null;
  let progressRaf = null;

  function buildDots() {
    slides.forEach((_, index) => {
      const dot = document.createElement("button");
      dot.type = "button";
      dot.className = "tab-dot" + (index === 0 ? " is-active" : "");
      dot.setAttribute("aria-label", `Ir a la diapositiva ${index + 1}`);
      dot.addEventListener("click", () => goTo(index));
      dotsContainer.appendChild(dot);
    });
  }

  function renderSlide(index) {
    const slide = slides[index];

    images.forEach((img) => img.classList.remove("is-active"));
    images[index].classList.add("is-active");

    dotsContainer.querySelectorAll(".tab-dot").forEach((dot, i) => {
      dot.classList.toggle("is-active", i === index);
    });

    tagEl.textContent = slide.tag;
    titleEl.textContent = slide.title;
    descEl.textContent = slide.desc;
    counterEl.textContent = `${String(index + 1).padStart(2, "0")}/${String(slides.length).padStart(2, "0")}`;
    liveRegion.textContent = `${slide.title}: ${slide.desc}`;
  }

  function goTo(index) {
    current = (index + slides.length) % slides.length;
    renderSlide(current);
    restartAutoplay();
  }

  function next() {
    goTo(current + 1);
  }

  function prev() {
    goTo(current - 1);
  }

  function animateProgress(timestamp) {
    if (!progressStart) progressStart = timestamp;
    const elapsed = timestamp - progressStart;
    const pct = Math.min((elapsed / AUTOPLAY_MS) * 100, 100);
    progressBar.style.width = pct + "%";
    if (pct < 100) progressRaf = requestAnimationFrame(animateProgress);
  }

  function startAutoplay() {
    progressStart = null;
    progressBar.style.width = "0%";
    progressRaf = requestAnimationFrame(animateProgress);
    autoplayTimer = setTimeout(next, AUTOPLAY_MS);
  }

  function stopAutoplay() {
    clearTimeout(autoplayTimer);
    cancelAnimationFrame(progressRaf);
  }

  function restartAutoplay() {
    stopAutoplay();
    startAutoplay();
  }

  function handleKeydown(event) {
    if (event.key === "ArrowRight") next();
    if (event.key === "ArrowLeft") prev();
  }

  let touchStartX = 0;
  function handleTouchStart(event) {
    touchStartX = event.changedTouches[0].screenX;
  }
  function handleTouchEnd(event) {
    const delta = event.changedTouches[0].screenX - touchStartX;
    if (Math.abs(delta) < 40) return;
    delta < 0 ? next() : prev();
  }

  function init() {
    buildDots();
    renderSlide(0);
    startAutoplay();

    nextBtn.addEventListener("click", next);
    prevBtn.addEventListener("click", prev);
    document.addEventListener("keydown", handleKeydown);

    sliderEl.addEventListener("mouseenter", stopAutoplay);
    sliderEl.addEventListener("mouseleave", restartAutoplay);

    sliderEl.addEventListener("touchstart", handleTouchStart);
    sliderEl.addEventListener("touchend", handleTouchEnd);
  }

  document.addEventListener("DOMContentLoaded", init);
})();
