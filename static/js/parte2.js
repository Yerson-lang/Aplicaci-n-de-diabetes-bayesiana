/**
 * JavaScript para Parte 2 - Inferencia Parametrica vs No Parametrica
 * VERSION CORREGIDA Y FUNCIONAL - UTF-8
 */

document.addEventListener('DOMContentLoaded', function() {
    console.log('Modulo Parte 2 cargado correctamente');

    setupAnalysisButton();

    setTimeout(() => {
        console.log('Cargando analisis por defecto...');
        performComparativeAnalysis();
    }, 500);

    console.log('Parte 2 inicializada');
});

function setupAnalysisButton() {
    const analyzeBtn = document.getElementById('analyze-btn');
    if (analyzeBtn) {
        analyzeBtn.addEventListener('click', function() {
            console.log('Boton Analizar presionado');
            performComparativeAnalysis();
        });
    }
}

async function performComparativeAnalysis() {
    try {
        console.log('Iniciando analisis comparativo...');

        const outcomeFilter = document.querySelector('input[name="outcome-filter"]:checked').value;
        const confidenceLevel = parseFloat(document.getElementById('confidence-level-select').value);

        console.log('Parametros:', { outcomeFilter, confidenceLevel });

        document.getElementById('results-section').style.display = 'none';
        document.getElementById('analysis-loading').classList.remove('d-none');

        const response = await fetch('/api/inference/compare', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                outcome: outcomeFilter,
                confidence_level: confidenceLevel
            })
        });

        const data = await response.json();
        console.log('Respuesta recibida:', data);

        if (!data.success) {
            throw new Error(data.error || 'Error en la peticion');
        }

        document.getElementById('analysis-loading').classList.add('d-none');
        displayComparativeResults(data);
        console.log('Analisis comparativo completado');

    } catch (error) {
        console.error('Error:', error);
        document.getElementById('analysis-loading').classList.add('d-none');
        alert('Error al realizar el analisis: ' + error.message);
    }
}

function displayComparativeResults(response) {
    const { comparison, report, graph } = response;

    console.log('Mostrando resultados comparativos...');

    displayRecommendation(comparison.recommendation);
    displaySummaryStats(report.data_summary);

    const graphData = JSON.parse(graph);
    Plotly.newPlot('comparison-plot', graphData.data, graphData.layout, {
        responsive: true,
        displayModeBar: true,
        displaylogo: false,
        modeBarButtonsToRemove: ['pan2d', 'lasso2d', 'select2d']
    });

    displayParametricResults(comparison.parametric);
    displayNonParametricResults(comparison.non_parametric);
    displayComparisonMetrics(comparison.comparison_summary);
    displayAdvantages(comparison.recommendation.advantages);
    displayAcademicConclusion(comparison);

    document.getElementById('results-section').style.display = 'block';
    document.getElementById('results-section').scrollIntoView({
        behavior: 'smooth',
        block: 'start'
    });

    console.log('Resultados mostrados correctamente');
}

function displayRecommendation(recommendation) {
    const alert = document.getElementById('recommendation-alert');
    const icon = document.getElementById('recommendation-icon');
    const title = document.getElementById('recommendation-title');
    const method = document.getElementById('recommendation-method');
    const reason = document.getElementById('recommendation-reason');

    if (recommendation.preferred_method === 'Parametrica') {
        alert.className = 'alert alert-primary alert-dismissible fade show shadow-lg mb-4';
        icon.className = 'fas fa-chart-line fa-3x me-3 text-primary';
    } else {
        alert.className = 'alert alert-success alert-dismissible fade show shadow-lg mb-4';
        icon.className = 'fas fa-bootstrap fa-3x me-3 text-success';
    }

    title.textContent = 'Metodo Recomendado';
    method.textContent = `Inferencia ${recommendation.preferred_method}`;
    reason.textContent = recommendation.reason;
}

function displaySummaryStats(stats) {
    animateCounter('stat-n', 0, stats.n, 800, '');
    animateCounter('stat-mean', 0, stats.mean, 1000, '');
    animateCounter('stat-median', 0, stats.median, 1000, '');
    animateCounter('stat-std', 0, stats.std, 1000, '');
    animateCounter('stat-min', 0, stats.min, 1000, '');
    animateCounter('stat-max', 0, stats.max, 1000, '');
}

function displayParametricResults(parametric) {
    document.getElementById('param-method').textContent = parametric.method;
    document.getElementById('param-mean').textContent = formatNumber(parametric.mean, 2);
    document.getElementById('param-std').textContent = formatNumber(parametric.std, 2);

    const ciMean = `[${formatNumber(parametric.ci_mean[0], 2)}, ${formatNumber(parametric.ci_mean[1], 2)}]`;
    document.getElementById('param-ci-mean').textContent = ciMean;

    const ciStd = `[${formatNumber(parametric.ci_std[0], 2)}, ${formatNumber(parametric.ci_std[1], 2)}]`;
    document.getElementById('param-ci-std').textContent = ciStd;

    const shapiro = parametric.normality_test.shapiro_wilk;
    document.getElementById('param-shapiro').textContent =
        `W = ${formatNumber(shapiro.statistic, 4)}, p = ${formatNumber(shapiro.p_value, 4)}`;

    const isNormalBadge = shapiro.is_normal ?
        '<span class="badge bg-success">Si (p > 0.05)</span>' :
        '<span class="badge bg-danger">No (p <= 0.05)</span>';
    document.getElementById('param-is-normal').innerHTML = isNormalBadge;
}

function displayNonParametricResults(nonparametric) {
    document.getElementById('nonparam-method').textContent = nonparametric.method;
    document.getElementById('nonparam-mean').textContent = formatNumber(nonparametric.mean, 2);
    document.getElementById('nonparam-median').textContent = formatNumber(nonparametric.median, 2);

    const ciMean = `[${formatNumber(nonparametric.ci_mean_bootstrap[0], 2)}, ${formatNumber(nonparametric.ci_mean_bootstrap[1], 2)}]`;
    document.getElementById('nonparam-ci-mean').textContent = ciMean;

    const ciMedian = `[${formatNumber(nonparametric.ci_median_bootstrap[0], 2)}, ${formatNumber(nonparametric.ci_median_bootstrap[1], 2)}]`;
    document.getElementById('nonparam-ci-median').textContent = ciMedian;

    document.getElementById('nonparam-bootstrap-n').textContent = formatNumber(nonparametric.n_bootstrap, 0);
    document.getElementById('nonparam-std').textContent = formatNumber(nonparametric.std, 2);
}

function displayComparisonMetrics(comparison) {
    animateCounter('ci-width-param', 0, comparison.ci_width_parametric, 1000, '');
    animateCounter('ci-width-nonparam', 0, comparison.ci_width_non_parametric, 1000, '');
    animateCounter('ci-overlap', 0, comparison.ci_overlap, 1000, '%');
}

function displayAdvantages(advantages) {
    const list = document.getElementById('advantages-list');
    list.innerHTML = '';

    advantages.forEach(advantage => {
        const li = document.createElement('li');
        li.innerHTML = `<i class="fas fa-check-circle text-success"></i> ${advantage}`;
        list.appendChild(li);
    });
}

function displayAcademicConclusion(comparison) {
    const conclusion = document.getElementById('academic-conclusion');
    const isNormal = comparison.comparison_summary.is_normal_distribution;

    if (isNormal) {
        conclusion.innerHTML = `
            Los datos de glucosa siguen aproximadamente una distribucion normal (test de Shapiro-Wilk: p > 0.05). 
            Por lo tanto, <strong>la inferencia parametrica</strong> es apropiada y ofrece mayor poder estadistico 
            con intervalos de confianza mas precisos. El supuesto de normalidad esta validado, lo que justifica 
            el uso de metodos basados en la distribucion normal y la distribucion t de Student.
        `;
    } else {
        conclusion.innerHTML = `
            Los datos de glucosa <strong>no siguen</strong> una distribucion normal (test de Shapiro-Wilk: p <= 0.05). 
            Por lo tanto, <strong>la inferencia no parametrica</strong> es mas apropiada. El metodo Bootstrap 
            proporciona estimaciones confiables sin requerir supuestos distribucionales, siendo mas robusto 
            ante la presencia de outliers o distribuciones asimetricas. El Kernel Density Estimation (KDE) 
            captura mejor la verdadera forma de la distribucion empirica.
        `;
    }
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
        element.textContent = formatNumber(current, 2) + suffix;
    }, 16);
}

function formatNumber(num, decimals = 2) {
    return num.toFixed(decimals).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

console.log('parte2.js cargado completamente');