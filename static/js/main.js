/**
 * JavaScript Principal - Funciones Globales
 * Maneja interacciones generales de la aplicacion
 */

// Esperar a que el DOM este cargado
document.addEventListener('DOMContentLoaded', function() {
    console.log('Aplicacion de Analisis Bayesiano cargada correctamente');

    // Inicializar tooltips de Bootstrap
    initializeTooltips();

    // Agregar animaciones suaves al scroll
    initializeSmoothScroll();

    // Agregar efectos de hover a las cards
    initializeCardEffects();
});

/**
 * Inicializa los tooltips de Bootstrap
 */
function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(
        document.querySelectorAll('[data-bs-toggle="tooltip"]')
    );
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

/**
 * Scroll suave para navegacion interna
 */
function initializeSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            if (href !== '#' && href !== '') {
                e.preventDefault();
                const target = document.querySelector(href);
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            }
        });
    });
}

/**
 * Efectos de hover para cards
 */
function initializeCardEffects() {
    const cards = document.querySelectorAll('.feature-card, .theory-card, .criteria-card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transition = 'all 0.3s ease';
        });
    });
}

/**
 * Muestra un toast de notificacion
 * @param {string} message - Mensaje a mostrar
 * @param {string} type - Tipo: success, error, info, warning
 */
function showToast(message, type = 'info') {
    const toastContainer = getOrCreateToastContainer();

    const toastId = 'toast-' + Date.now();
    const icons = {
        success: 'fa-check-circle',
        error: 'fa-exclamation-circle',
        info: 'fa-info-circle',
        warning: 'fa-exclamation-triangle'
    };

    const colors = {
        success: 'success',
        error: 'danger',
        info: 'primary',
        warning: 'warning'
    };

    const toastHTML = `
        <div id="${toastId}" class="toast align-items-center text-white bg-${colors[type]} border-0" role="alert" aria-live="assertive" aria-atomic="true">
            <div class="d-flex">
                <div class="toast-body">
                    <i class="fas ${icons[type]} me-2"></i>
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
            </div>
        </div>
    `;

    toastContainer.insertAdjacentHTML('beforeend', toastHTML);

    const toastElement = document.getElementById(toastId);
    const toast = new bootstrap.Toast(toastElement, {
        autohide: true,
        delay: 4000
    });

    toast.show();

    toastElement.addEventListener('hidden.bs.toast', function() {
        this.remove();
    });
}

/**
 * Obtiene o crea el contenedor de toasts
 */
function getOrCreateToastContainer() {
    let container = document.getElementById('toast-container');
    if (!container) {
        container = document.createElement('div');
        container.id = 'toast-container';
        container.className = 'toast-container position-fixed top-0 end-0 p-3';
        container.style.zIndex = '9999';
        document.body.appendChild(container);
    }
    return container;
}

/**
 * Formatea un numero con separador de miles
 * @param {number} num - Numero a formatear
 * @param {number} decimals - Cantidad de decimales
 * @returns {string}
 */
function formatNumber(num, decimals = 2) {
    return num.toFixed(decimals).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

/**
 * Muestra un spinner de carga
 * @param {string} elementId - ID del elemento donde mostrar el spinner
 */
function showLoading(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.classList.remove('d-none');
    }
}

/**
 * Oculta un spinner de carga
 * @param {string} elementId - ID del elemento del spinner
 */
function hideLoading(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.classList.add('d-none');
    }
}

/**
 * Muestra un elemento
 * @param {string} elementId - ID del elemento
 */
function showElement(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.style.display = 'block';
        element.classList.add('fade-in');
    }
}

/**
 * Oculta un elemento
 * @param {string} elementId - ID del elemento
 */
function hideElement(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.style.display = 'none';
    }
}

/**
 * Realiza una peticion API generica
 * @param {string} url - URL del endpoint
 * @param {object} data - Datos a enviar
 * @param {string} method - Metodo HTTP
 * @returns {Promise}
 */
async function apiRequest(url, data = null, method = 'POST') {
    try {
        const options = {
            method: method,
            headers: {
                'Content-Type': 'application/json',
            }
        };

        if (data && method !== 'GET') {
            options.body = JSON.stringify(data);
        }

        const response = await fetch(url, options);
        const result = await response.json();

        if (!result.success) {
            throw new Error(result.error || 'Error en la peticion');
        }

        return result;
    } catch (error) {
        console.error('Error en API request:', error);
        showToast(error.message, 'error');
        throw error;
    }
}

/**
 * Actualiza el texto de un badge de un slider
 * @param {string} sliderId - ID del slider
 * @param {string} badgeId - ID del badge
 * @param {string} suffix - Sufijo (%, mg/dL, etc)
 */
function updateSliderBadge(sliderId, badgeId, suffix = '%') {
    const slider = document.getElementById(sliderId);
    const badge = document.getElementById(badgeId);

    if (slider && badge) {
        slider.addEventListener('input', function() {
            badge.textContent = this.value + suffix;
        });
    }
}

/**
 * Copia texto al portapapeles
 * @param {string} text - Texto a copiar
 */
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showToast('Copiado al portapapeles', 'success');
    }).catch(err => {
        console.error('Error al copiar:', err);
        showToast('Error al copiar al portapapeles', 'error');
    });
}

/**
 * Descarga datos como archivo JSON
 * @param {object} data - Datos a descargar
 * @param {string} filename - Nombre del archivo
 */
function downloadJSON(data, filename = 'data.json') {
    const dataStr = JSON.stringify(data, null, 2);
    const dataBlob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(dataBlob);
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
    showToast('Archivo descargado correctamente', 'success');
}

/**
 * Animacion de conteo para numeros
 * @param {string} elementId - ID del elemento
 * @param {number} start - Valor inicial
 * @param {number} end - Valor final
 * @param {number} duration - Duracion en ms
 * @param {string} suffix - Sufijo opcional
 */
function animateCounter(elementId, start, end, duration = 1000, suffix = '') {
    const element = document.getElementById(elementId);
    if (!element) return;

    const range = end - start;
    const increment = range / (duration / 16);
    let current = start;

    const timer = setInterval(() => {
        current += increment;
        if ((increment > 0 && current >= end) || (increment < 0 && current <= end)) {
            current = end;
            clearInterval(timer);
        }
        element.textContent = formatNumber(current, 2) + suffix;
    }, 16);
}

// Exportar funciones para uso global
window.appUtils = {
    showToast,
    formatNumber,
    showLoading,
    hideLoading,
    showElement,
    hideElement,
    apiRequest,
    updateSliderBadge,
    copyToClipboard,
    downloadJSON,
    animateCounter
};