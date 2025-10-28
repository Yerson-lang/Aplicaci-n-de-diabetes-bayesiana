/**
 * JavaScript para Parte 1 - Paradoja del Falso Positivo
 * VERSION CORREGIDA Y FUNCIONAL - UTF-8
 */

document.addEventListener('DOMContentLoaded', function() {
    console.log('Modulo Parte 1 cargado correctamente');

    initializeSliders();
    setupInteractiveAnalysis();
    setupGlucoseAnalysis();
    loadDefaultExample();

    console.log('Parte 1 inicializada');
});

function initializeSliders() {
    const sensitivitySlider = document.getElementById('sensitivity-slider');
    const sensitivityValue = document.getElementById('sensitivity-value');

    if (sensitivitySlider && sensitivityValue) {
        sensitivitySlider.addEventListener('input', function() {
            sensitivityValue.textContent = this.value + '%';
        });
    }

    const specificitySlider = document.getElementById('specificity-slider');
    const specificityValue = document.getElementById('specificity-value');

    if (specificitySlider && specificityValue) {
        specificitySlider.addEventListener('input', function() {
            specificityValue.textContent = this.value + '%';
        });
    }

    const prevalenceSlider = document.getElementById('prevalence-slider');
    const prevalenceValue = document.getElementById('prevalence-value');

    if (prevalenceSlider && prevalenceValue) {
        prevalenceSlider.addEventListener('input', function() {
            prevalenceValue.textContent = this.value + '%';
        });
    }

    const glucoseSlider = document.getElementById('glucose-threshold-slider');
    const glucoseValue = document.getElementById('glucose-threshold-value');

    if (glucoseSlider && glucoseValue) {
        glucoseSlider.addEventListener('input', function() {
            glucoseValue.textContent = this.value + ' mg/dL';
        });
    }
}

function setupInteractiveAnalysis() {
    const calculateBtn = document.getElementById('calculate-btn');
    if (calculateBtn) {
        calculateBtn.addEventListener('click', function() {
            console.log('Boton Calcular presionado');
            performBayesianAnalysis();
        });
    }
}

function setupGlucoseAnalysis() {
    const glucoseBtn = document.getElementById('glucose-calculate-btn');
    if (glucoseBtn) {
        glucoseBtn.addEventListener('click', function() {
            console.log('Boton Analizar Glucosa presionado');
            performGlucoseAnalysis();
        });
    }
}

function loadDefaultExample() {
    const sensitivitySlider = document.getElementById('sensitivity-slider');
    const specificitySlider = document.getElementById('specificity-slider');
    const prevalenceSlider = document.getElementById('prevalence-slider');

    if (sensitivitySlider) sensitivitySlider.value = 95;
    if (specificitySlider) specificitySlider.value = 98;
    if (prevalenceSlider) prevalenceSlider.value = 1;

    const sensitivityValue = document.getElementById('sensitivity-value');
    const specificityValue = document.getElementById('specificity-value');
    const prevalenceValue = document.getElementById('prevalence-value');

    if (sensitivityValue) sensitivityValue.textContent = '95%';
    if (specificityValue) specificityValue.textContent = '98%';
    if (prevalenceValue) prevalenceValue.textContent = '1%';
}

async function performBayesianAnalysis() {
    try {
        console.log('Iniciando analisis bayesiano...');

        const sensitivity = parseFloat(document.getElementById('sensitivity-slider').value) / 100;
        const specificity = parseFloat(document.getElementById('specificity-slider').value) / 100;
        const prevalence = parseFloat(document.getElementById('prevalence-slider').value) / 100;

        console.log('Parametros:', { sensitivity, specificity, prevalence });

        if (isNaN(sensitivity) || isNaN(specificity) || isNaN(prevalence)) {
            alert('Por favor ingrese valores validos');
            return;
        }

        document.getElementById('results-container').style.display = 'none';
        document.getElementById('loading-spinner').classList.remove('d-none');

        const response = await fetch('/api/bayes/calculate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                sensitivity: sensitivity,
                specificity: specificity,
                prevalence: prevalence
            })
        });

        const data = await response.json();
        console.log('Respuesta recibida:', data);

        if (!data.success) {
            throw new Error(data.error || 'Error en la peticion');
        }

        document.getElementById('loading-spinner').classList.add('d-none');
        displayBayesianResults(data);
        console.log('Analisis completado');

    } catch (error) {
        console.error('Error:', error);
        document.getElementById('loading-spinner').classList.add('d-none');
        alert('Error al realizar el analisis: ' + error.message);
    }
}

function displayBayesianResults(response) {
    const { results, confusion_matrix, explanation, graph } = response;

    console.log('Mostrando resultados...');

    const ppvPercentage = (results.ppv * 100).toFixed(2);
    document.getElementById('ppv-display').textContent = ppvPercentage + '%';

    const ppvExplanation = document.getElementById('ppv-explanation');
    const ppvAlert = ppvExplanation.parentElement;

    if (results.ppv < 0.5) {
        ppvExplanation.innerHTML = `
            <strong>PARADOJA DETECTADA!</strong> Solo el ${ppvPercentage}% de las personas con test positivo 
            realmente tienen la enfermedad. Esto significa que <strong>${(100 - ppvPercentage).toFixed(2)}%</strong> 
            son FALSOS POSITIVOS.
        `;
        ppvAlert.classList.remove('alert-info', 'alert-success');
        ppvAlert.classList.add('alert-danger');
    } else {
        ppvExplanation.innerHTML = `
            El ${ppvPercentage}% de las personas con test positivo tienen la enfermedad. 
            La mayoria de los tests positivos son correctos.
        `;
        ppvAlert.classList.remove('alert-info', 'alert-danger');
        ppvAlert.classList.add('alert-success');
    }

    const graphData = JSON.parse(graph);
    Plotly.newPlot('bayes-plot', graphData.data, graphData.layout, {
        responsive: true,
        displayModeBar: true,
        displaylogo: false,
        modeBarButtonsToRemove: ['pan2d', 'lasso2d', 'select2d']
    });

    document.getElementById('paradox-text').textContent = explanation.explanation.message;

    const paradoxCard = document.getElementById('paradox-explanation-card');
    const cardHeader = paradoxCard.querySelector('.card-header');

    if (explanation.is_paradox) {
        cardHeader.classList.remove('bg-gradient-success');
        cardHeader.classList.add('bg-gradient-danger');
    } else {
        cardHeader.classList.remove('bg-gradient-danger');
        cardHeader.classList.add('bg-gradient-success');
    }

    document.getElementById('results-container').style.display = 'block';
    document.getElementById('results-container').scrollIntoView({
        behavior: 'smooth',
        block: 'start'
    });

    console.log('Resultados mostrados correctamente');
}

async function performGlucoseAnalysis() {
    try {
        console.log('Iniciando analisis de glucosa...');

        const threshold = parseFloat(document.getElementById('glucose-threshold-slider').value);

        if (isNaN(threshold)) {
            alert('Por favor ingrese un umbral valido');
            return;
        }

        document.getElementById('glucose-results-container').style.display = 'none';
        document.getElementById('glucose-loading-spinner').classList.remove('d-none');

        const response = await fetch('/api/glucose/diagnostic', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                threshold: threshold
            })
        });

        const data = await response.json();
        console.log('Respuesta glucosa recibida:', data);

        if (!data.success) {
            throw new Error(data.error || 'Error en la peticion');
        }

        document.getElementById('glucose-loading-spinner').classList.add('d-none');
        displayGlucoseResults(data);
        console.log('Analisis de glucosa completado');

    } catch (error) {
        console.error('Error:', error);
        document.getElementById('glucose-loading-spinner').classList.add('d-none');
        alert('Error al realizar el analisis: ' + error.message);
    }
}

function displayGlucoseResults(response) {
    const { results, explanation, graph } = response;

    console.log('Mostrando resultados de glucosa...');

    animateCounter('glucose-sensitivity', 0, results.sensitivity * 100, 1000, '%');
    animateCounter('glucose-specificity', 0, results.specificity * 100, 1000, '%');
    animateCounter('glucose-prevalence', 0, results.prevalence * 100, 1000, '%');
    animateCounter('glucose-ppv', 0, results.ppv * 100, 1000, '%');

    const graphData = JSON.parse(graph);
    Plotly.newPlot('glucose-plot', graphData.data, graphData.layout, {
        responsive: true,
        displayModeBar: true,
        displaylogo: false,
        modeBarButtonsToRemove: ['pan2d', 'lasso2d', 'select2d']
    });

    document.getElementById('glucose-paradox-text').textContent = explanation.explanation.message;

    const paradoxCard = document.getElementById('glucose-paradox-card');
    const cardHeader = paradoxCard.querySelector('.card-header');

    if (explanation.is_paradox) {
        cardHeader.classList.remove('bg-gradient-success');
        cardHeader.classList.add('bg-gradient-danger');
    } else {
        cardHeader.classList.remove('bg-gradient-danger');
        cardHeader.classList.add('bg-gradient-success');
    }

    document.getElementById('glucose-results-container').style.display = 'block';
    document.getElementById('glucose-results-container').scrollIntoView({
        behavior: 'smooth',
        block: 'start'
    });

    console.log('Resultados de glucosa mostrados');
}

function animateCounter(elementId, start, end, duration, suffix = '') {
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
        element.textContent = current.toFixed(2) + suffix;
    }, 16);
}

function formatNumber(num, decimals = 2) {
    return num.toFixed(decimals).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

console.log('parte1.js cargado completamente');