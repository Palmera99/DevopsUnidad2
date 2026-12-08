const healthBadge = document.getElementById("health-badge");
const healthText = document.getElementById("health-text");
const apiServiceName = document.getElementById("api-service-name");
const lastCheck = document.getElementById("last-check");
const docCount = document.getElementById("doc-count");
const docsGrid = document.getElementById("docs-grid");
const categorySelect = document.getElementById("category-select");
const searchInput = document.getElementById("search-input");
const refreshBtn = document.getElementById("refresh-btn");

let categoriasCargadas = false;

async function verificarSalud() {
  try {
    const res = await fetch("/health");
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();

    healthBadge.className = "health-badge ok";
    healthText.textContent = `Servicio operativo (${data.status.toUpperCase()})`;
    apiServiceName.textContent = `${data.service} v${data.version} [${data.environment}]`;
    lastCheck.textContent = new Date(data.timestamp).toLocaleTimeString("es-CL");
  } catch (err) {
    healthBadge.className = "health-badge error";
    healthText.textContent = "API no disponible";
    apiServiceName.textContent = "Sin conexión con contenedor api:5000";
    lastCheck.textContent = new Date().toLocaleTimeString("es-CL");
  }
}

async function cargarDocumentos() {
  const categoria = categorySelect.value;
  const q = searchInput.value.trim();

  const params = new URLSearchParams();
  if (categoria && categoria !== "todas") params.append("categoria", categoria);
  if (q) params.append("q", q);

  const query = params.toString() ? `?${params.toString()}` : "";

  try {
    const res = await fetch(`/api/documentos${query}`);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();

    if (!categoriasCargadas && Array.isArray(data.categorias_disponibles)) {
      data.categorias_disponibles.forEach((cat) => {
        const opt = document.createElement("option");
        opt.value = cat;
        opt.textContent = cat;
        categorySelect.appendChild(opt);
      });
      categoriasCargadas = true;
    }

    docCount.textContent = data.total;
    renderizarDocumentos(data.documentos);
  } catch (err) {
    docsGrid.innerHTML = `<p class="loading-msg">Error al consultar /api/documentos a través de la red interna Docker.</p>`;
  }
}

function renderizarDocumentos(documentos) {
  if (!documentos || documentos.length === 0) {
    docsGrid.innerHTML = `<p class="loading-msg">No se encontraron documentos para los criterios seleccionados.</p>`;
    return;
  }

  docsGrid.innerHTML = documentos
    .map(
      (doc) => `
      <article class="doc-card">
        <div class="doc-header">
          <span class="doc-code">${doc.codigo}</span>
          <span class="doc-category">${doc.categoria}</span>
        </div>
        <h2 class="doc-title">${doc.titulo}</h2>
        <p class="doc-summary">${doc.resumen}</p>
        <div class="doc-meta">
          <span><strong>Responsable:</strong> ${doc.responsable}</span>
          <span class="version-pill">${doc.version} &bull; ${doc.estado}</span>
        </div>
        <div class="doc-meta">
          <span>Actualizado: ${doc.fecha_actualizacion}</span>
        </div>
      </article>
    `
    )
    .join("");
}

categorySelect.addEventListener("change", cargarDocumentos);
searchInput.addEventListener("input", cargarDocumentos);
refreshBtn.addEventListener("click", () => {
  verificarSalud();
  cargarDocumentos();
});

// Carga inicial
verificarSalud();
cargarDocumentos();
