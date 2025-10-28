"""
Módulo para Inferencia Estadística: Paramétrica vs No Paramétrica
Compara ambos enfoques usando datos reales de glucosa
VERSIÓN CORREGIDA - Sin errores de JSON serialization
"""

import numpy as np
import pandas as pd
from scipy import stats
from scipy.stats import norm, t, gaussian_kde
from sklearn.utils import resample
import plotly.graph_objs as go
from plotly.subplots import make_subplots


class StatisticalInference:
    """
    Clase para comparar inferencia paramétrica y no paramétrica
    """
    
    def __init__(self, data, confidence_level=0.95):
        """
        Inicializa el analizador de inferencia estadística
        
        Args:
            data (array-like): Datos a analizar
            confidence_level (float): Nivel de confianza para intervalos
        """
        self.data = np.array(data)
        self.confidence_level = confidence_level
        self.alpha = 1 - confidence_level
        
    def parametric_inference(self):
        """
        Realiza inferencia paramétrica asumiendo distribución normal
        
        Asume que los datos siguen una distribución Normal(μ, σ²)
        Estima parámetros usando Maximum Likelihood Estimation (MLE)
        
        Returns:
            dict: Resultados de inferencia paramétrica
        """
        n = len(self.data)
        
        # Estimación de parámetros (MLE para distribución normal)
        mean_estimate = float(np.mean(self.data))
        std_estimate = float(np.std(self.data, ddof=1))  # ddof=1 para muestra
        
        # Error estándar de la media
        se_mean = float(std_estimate / np.sqrt(n))
        
        # Intervalo de confianza para la media (usando distribución t)
        t_critical = t.ppf(1 - self.alpha/2, df=n-1)
        ci_mean_lower = float(mean_estimate - t_critical * se_mean)
        ci_mean_upper = float(mean_estimate + t_critical * se_mean)
        
        # Intervalo de confianza para la desviación estándar (usando Chi-cuadrado)
        chi2_lower = stats.chi2.ppf(self.alpha/2, df=n-1)
        chi2_upper = stats.chi2.ppf(1 - self.alpha/2, df=n-1)
        ci_std_lower = float(np.sqrt((n-1) * std_estimate**2 / chi2_upper))
        ci_std_upper = float(np.sqrt((n-1) * std_estimate**2 / chi2_lower))
        
        # Test de normalidad (Shapiro-Wilk)
        shapiro_stat, shapiro_p = stats.shapiro(self.data)
        is_normal = bool(shapiro_p > 0.05)  # Convertir a bool nativo de Python
        
        # Test de normalidad adicional (Kolmogorov-Smirnov)
        ks_stat, ks_p = stats.kstest(self.data, 'norm', 
                                     args=(mean_estimate, std_estimate))
        
        # Predicción de valores usando la distribución estimada
        x_range = np.linspace(self.data.min(), self.data.max(), 1000)
        predicted_pdf = norm.pdf(x_range, mean_estimate, std_estimate)
        
        return {
            'method': 'Paramétrica (Distribución Normal)',
            'assumption': 'Los datos siguen una distribución Normal(μ, σ²)',
            'mean': mean_estimate,
            'std': std_estimate,
            'se_mean': se_mean,
            'ci_mean': (ci_mean_lower, ci_mean_upper),
            'ci_std': (ci_std_lower, ci_std_upper),
            'sample_size': int(n),
            'normality_test': {
                'shapiro_wilk': {
                    'statistic': float(shapiro_stat), 
                    'p_value': float(shapiro_p), 
                    'is_normal': is_normal
                },
                'kolmogorov_smirnov': {
                    'statistic': float(ks_stat), 
                    'p_value': float(ks_p)
                }
            },
            'predicted_pdf': {
                'x': x_range.tolist(), 
                'y': predicted_pdf.tolist()
            }
        }
    
    def non_parametric_inference(self, n_bootstrap=10000):
        """
        Realiza inferencia no paramétrica sin asumir distribución
        
        Usa Bootstrap para estimar intervalos de confianza
        Usa Kernel Density Estimation para estimar la distribución
        
        Args:
            n_bootstrap (int): Número de muestras bootstrap
            
        Returns:
            dict: Resultados de inferencia no paramétrica
        """
        n = len(self.data)
        
        # Estadísticos de la muestra original
        median_estimate = float(np.median(self.data))
        mean_estimate = float(np.mean(self.data))
        
        # BOOTSTRAP para intervalos de confianza
        bootstrap_means = []
        bootstrap_medians = []
        bootstrap_stds = []
        
        np.random.seed(42)  # Para reproducibilidad
        for _ in range(n_bootstrap):
            # Remuestreo con reemplazo
            bootstrap_sample = resample(self.data, n_samples=n, replace=True)
            bootstrap_means.append(np.mean(bootstrap_sample))
            bootstrap_medians.append(np.median(bootstrap_sample))
            bootstrap_stds.append(np.std(bootstrap_sample, ddof=1))
        
        bootstrap_means = np.array(bootstrap_means)
        bootstrap_medians = np.array(bootstrap_medians)
        bootstrap_stds = np.array(bootstrap_stds)
        
        # Intervalos de confianza usando percentiles
        ci_mean_lower = float(np.percentile(bootstrap_means, self.alpha/2 * 100))
        ci_mean_upper = float(np.percentile(bootstrap_means, (1 - self.alpha/2) * 100))
        
        ci_median_lower = float(np.percentile(bootstrap_medians, self.alpha/2 * 100))
        ci_median_upper = float(np.percentile(bootstrap_medians, (1 - self.alpha/2) * 100))
        
        ci_std_lower = float(np.percentile(bootstrap_stds, self.alpha/2 * 100))
        ci_std_upper = float(np.percentile(bootstrap_stds, (1 - self.alpha/2) * 100))
        
        # KERNEL DENSITY ESTIMATION (KDE)
        kde = gaussian_kde(self.data)
        x_range = np.linspace(self.data.min(), self.data.max(), 1000)
        estimated_pdf = kde(x_range)
        
        return {
            'method': 'No Paramétrica (Bootstrap + KDE)',
            'assumption': 'No se asume ninguna distribución específica',
            'mean': mean_estimate,
            'median': median_estimate,
            'std': float(np.std(self.data, ddof=1)),
            'ci_mean_bootstrap': (ci_mean_lower, ci_mean_upper),
            'ci_median_bootstrap': (ci_median_lower, ci_median_upper),
            'ci_std_bootstrap': (ci_std_lower, ci_std_upper),
            'sample_size': int(n),
            'n_bootstrap': int(n_bootstrap),
            'bootstrap_distributions': {
                'means': bootstrap_means.tolist(),
                'medians': bootstrap_medians.tolist(),
                'stds': bootstrap_stds.tolist()
            },
            'estimated_pdf': {
                'x': x_range.tolist(), 
                'y': estimated_pdf.tolist()
            }
        }
    
    def compare_methods(self):
        """
        Compara inferencia paramétrica vs no paramétrica
        
        Returns:
            dict: Comparación detallada de ambos métodos
        """
        parametric = self.parametric_inference()
        non_parametric = self.non_parametric_inference()
        
        # Calcular diferencias en los intervalos de confianza
        ci_width_parametric = float(parametric['ci_mean'][1] - parametric['ci_mean'][0])
        ci_width_non_parametric = float(non_parametric['ci_mean_bootstrap'][1] - non_parametric['ci_mean_bootstrap'][0])
        
        # Determinar cuál método es más apropiado
        is_normal = parametric['normality_test']['shapiro_wilk']['is_normal']
        
        if is_normal:
            recommendation = {
                'preferred_method': 'Paramétrica',
                'reason': 'Los datos siguen una distribución aproximadamente normal. '
                         'El método paramétrico es más eficiente y produce intervalos más precisos.',
                'advantages': [
                    'Mayor poder estadístico',
                    'Intervalos de confianza más estrechos',
                    'Supuestos validados por tests de normalidad',
                    'Interpretación más directa de parámetros'
                ]
            }
        else:
            recommendation = {
                'preferred_method': 'No Paramétrica',
                'reason': 'Los datos no siguen una distribución normal. '
                         'El método no paramétrico es más robusto y no requiere supuestos distribucionales.',
                'advantages': [
                    'No requiere supuestos distribucionales',
                    'Robusto ante outliers',
                    'Más apropiado para distribuciones asimétricas',
                    'Bootstrap proporciona estimaciones confiables'
                ]
            }
        
        comparison = {
            'parametric': parametric,
            'non_parametric': non_parametric,
            'comparison_summary': {
                'mean_difference': float(abs(parametric['mean'] - non_parametric['mean'])),
                'ci_width_parametric': ci_width_parametric,
                'ci_width_non_parametric': ci_width_non_parametric,
                'ci_overlap': float(self._calculate_ci_overlap(
                    parametric['ci_mean'], 
                    non_parametric['ci_mean_bootstrap']
                )),
                'is_normal_distribution': is_normal
            },
            'recommendation': recommendation
        }
        
        return comparison
    
    def _calculate_ci_overlap(self, ci1, ci2):
        """Calcula el porcentaje de solapamiento entre dos intervalos de confianza"""
        overlap_start = max(ci1[0], ci2[0])
        overlap_end = min(ci1[1], ci2[1])
        
        if overlap_start >= overlap_end:
            return 0.0
        
        overlap_length = overlap_end - overlap_start
        ci1_length = ci1[1] - ci1[0]
        ci2_length = ci2[1] - ci2[0]
        avg_length = (ci1_length + ci2_length) / 2
        
        return (overlap_length / avg_length) * 100
    
    def plot_comparison(self):
        """
        Crea visualización comparativa de ambos métodos
        
        Returns:
            plotly.graph_objs.Figure: Figura de Plotly
        """
        comparison = self.compare_methods()
        parametric = comparison['parametric']
        non_parametric = comparison['non_parametric']
        
        # Crear subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=(
                'Distribución de Datos + Estimaciones',
                'Intervalos de Confianza: Media',
                'Distribuciones Bootstrap (No Paramétrica)',
                'Test de Normalidad'
            ),
            specs=[
                [{'type': 'scatter'}, {'type': 'bar'}],
                [{'type': 'histogram'}, {'type': 'scatter'}]
            ]
        )
        
        # 1. Histograma + PDF estimadas
        fig.add_trace(
            go.Histogram(
                x=self.data,
                name='Datos Reales',
                opacity=0.6,
                histnorm='probability density',
                marker_color='lightblue',
                nbinsx=30
            ),
            row=1, col=1
        )
        
        # Línea de distribución paramétrica (Normal)
        fig.add_trace(
            go.Scatter(
                x=parametric['predicted_pdf']['x'],
                y=parametric['predicted_pdf']['y'],
                name='Paramétrica (Normal)',
                line=dict(color='red', width=3),
                mode='lines'
            ),
            row=1, col=1
        )
        
        # Línea de distribución no paramétrica (KDE)
        fig.add_trace(
            go.Scatter(
                x=non_parametric['estimated_pdf']['x'],
                y=non_parametric['estimated_pdf']['y'],
                name='No Paramétrica (KDE)',
                line=dict(color='green', width=3, dash='dash'),
                mode='lines'
            ),
            row=1, col=1
        )
        
        # 2. Comparación de intervalos de confianza
        methods = ['Paramétrica', 'No Paramétrica']
        ci_means = [parametric['mean'], non_parametric['mean']]
        ci_lower = [parametric['ci_mean'][0], non_parametric['ci_mean_bootstrap'][0]]
        ci_upper = [parametric['ci_mean'][1], non_parametric['ci_mean_bootstrap'][1]]
        
        fig.add_trace(
            go.Bar(
                x=methods,
                y=ci_means,
                error_y=dict(
                    type='data',
                    symmetric=False,
                    array=[u - m for u, m in zip(ci_upper, ci_means)],
                    arrayminus=[m - l for m, l in zip(ci_means, ci_lower)]
                ),
                marker_color=['#3498db', '#2ecc71'],
                text=[f'{m:.2f}' for m in ci_means],
                textposition='auto',
                name='Media ± IC'
            ),
            row=1, col=2
        )
        
        # 3. Distribución Bootstrap de medias
        fig.add_trace(
            go.Histogram(
                x=non_parametric['bootstrap_distributions']['means'],
                name='Bootstrap: Medias',
                marker_color='green',
                opacity=0.7,
                nbinsx=50
            ),
            row=2, col=1
        )
        
        # 4. Q-Q Plot para test de normalidad
        theoretical_quantiles = stats.probplot(self.data, dist="norm")[0][0]
        sample_quantiles = stats.probplot(self.data, dist="norm")[0][1]
        
        fig.add_trace(
            go.Scatter(
                x=theoretical_quantiles,
                y=sample_quantiles,
                mode='markers',
                marker=dict(color='blue', size=6),
                name='Q-Q Plot'
            ),
            row=2, col=2
        )
        
        # Línea de referencia (distribución normal perfecta)
        fig.add_trace(
            go.Scatter(
                x=theoretical_quantiles,
                y=theoretical_quantiles,
                mode='lines',
                line=dict(color='red', dash='dash'),
                name='Normal Teórica'
            ),
            row=2, col=2
        )
        
        # Actualizar axes labels
        fig.update_xaxes(title_text="Glucosa (mg/dL)", row=1, col=1)
        fig.update_yaxes(title_text="Densidad", row=1, col=1)
        
        fig.update_xaxes(title_text="Método", row=1, col=2)
        fig.update_yaxes(title_text="Media Estimada", row=1, col=2)
        
        fig.update_xaxes(title_text="Media Bootstrap", row=2, col=1)
        fig.update_yaxes(title_text="Frecuencia", row=2, col=1)
        
        fig.update_xaxes(title_text="Cuantiles Teóricos", row=2, col=2)
        fig.update_yaxes(title_text="Cuantiles de Muestra", row=2, col=2)
        
        # Layout general
        fig.update_layout(
            title_text=f"Comparación: Inferencia Paramétrica vs No Paramétrica<br>"
                      f"<sub>Recomendación: {comparison['recommendation']['preferred_method']}</sub>",
            height=900,
            showlegend=True,
            template='plotly_white'
        )
        
        return fig
    
    def generate_report(self):
        """
        Genera un reporte completo en formato de diccionario
        
        Returns:
            dict: Reporte detallado con toda la información
        """
        comparison = self.compare_methods()
        
        report = {
            'data_summary': {
                'n': int(len(self.data)),
                'mean': float(np.mean(self.data)),
                'median': float(np.median(self.data)),
                'std': float(np.std(self.data, ddof=1)),
                'min': float(np.min(self.data)),
                'max': float(np.max(self.data)),
                'q1': float(np.percentile(self.data, 25)),
                'q3': float(np.percentile(self.data, 75))
            },
            'parametric_analysis': comparison['parametric'],
            'non_parametric_analysis': comparison['non_parametric'],
            'comparison': comparison['comparison_summary'],
            'recommendation': comparison['recommendation'],
            'mathematical_formulas': self._get_formulas()
        }
        
        return report
    
    def _get_formulas(self):
        """Retorna las fórmulas matemáticas usadas"""
        return {
            'parametric': {
                'mean_estimate': 'μ̂ = (1/n) Σ xᵢ',
                'std_estimate': 'σ̂ = √[(1/(n-1)) Σ (xᵢ - μ̂)²]',
                'ci_mean': 'IC(μ) = μ̂ ± t(α/2, n-1) × (σ̂/√n)',
                'normal_pdf': 'f(x) = (1/σ√(2π)) exp(-(x-μ)²/(2σ²))'
            },
            'non_parametric': {
                'bootstrap': 'Remuestreo con reemplazo: X* ~ F̂ₙ',
                'kde': 'f̂(x) = (1/nh) Σ K((x - xᵢ)/h)',
                'ci_bootstrap': 'IC = [percentil(α/2), percentil(1-α/2)]'
            }
        }


def analyze_glucose_distribution(df):
    """
    Analiza la distribución de glucosa en el dataset
    
    Args:
        df (pd.DataFrame): DataFrame con datos de diabetes
        
    Returns:
        dict: Análisis completo de la distribución de glucosa
    """
    glucose_data = df['Glucose'].values
    
    # Crear instancia del analizador
    analyzer = StatisticalInference(glucose_data, confidence_level=0.95)
    
    # Generar reporte completo
    report = analyzer.generate_report()
    
    # Análisis separado por grupo (con/sin diabetes)
    glucose_diabetes = df[df['Outcome'] == 1]['Glucose'].values
    glucose_no_diabetes = df[df['Outcome'] == 0]['Glucose'].values
    
    analyzer_diabetes = StatisticalInference(glucose_diabetes)
    analyzer_no_diabetes = StatisticalInference(glucose_no_diabetes)
    
    report['by_outcome'] = {
        'with_diabetes': analyzer_diabetes.compare_methods(),
        'without_diabetes': analyzer_no_diabetes.compare_methods()
    }
    
    return report