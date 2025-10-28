"""
Módulo para Análisis Bayesiano - Paradoja del Falso Positivo
Implementa el Teorema de Bayes para pruebas diagnósticas
"""

import numpy as np
import pandas as pd
import plotly.graph_objs as go
from plotly.subplots import make_subplots


class BayesianAnalyzer:
    """
    Clase para análisis bayesiano de pruebas diagnósticas
    Demuestra la paradoja del falso positivo
    """
    
    def __init__(self, sensitivity, specificity, prevalence):
        """
        Inicializa el analizador bayesiano
        
        Args:
            sensitivity (float): Sensibilidad de la prueba (0-1)
            specificity (float): Especificidad de la prueba (0-1)
            prevalence (float): Prevalencia de la enfermedad (0-1)
        """
        self.sensitivity = sensitivity
        self.specificity = specificity
        self.prevalence = prevalence
        
    def calculate_bayes_theorem(self):
        """
        Calcula el Valor Predictivo Positivo usando el Teorema de Bayes
        
        Teorema de Bayes:
        P(Enfermo|Test+) = P(Test+|Enfermo) * P(Enfermo) / P(Test+)
        
        Returns:
            dict: Resultados del análisis bayesiano
        """
        # P(Test+ | Enfermo) = Sensibilidad
        p_test_pos_given_disease = self.sensitivity
        
        # P(Test+ | Sano) = 1 - Especificidad (Falsos Positivos)
        p_test_pos_given_healthy = 1 - self.specificity
        
        # P(Enfermo) = Prevalencia
        p_disease = self.prevalence
        
        # P(Sano) = 1 - Prevalencia
        p_healthy = 1 - self.prevalence
        
        # P(Test+) = P(Test+|Enfermo)*P(Enfermo) + P(Test+|Sano)*P(Sano)
        p_test_positive = (p_test_pos_given_disease * p_disease + 
                          p_test_pos_given_healthy * p_healthy)
        
        # TEOREMA DE BAYES: P(Enfermo|Test+)
        ppv = (p_test_pos_given_disease * p_disease) / p_test_positive
        
        # Valor Predictivo Negativo: P(Sano|Test-)
        p_test_neg_given_disease = 1 - self.sensitivity
        p_test_neg_given_healthy = self.specificity
        p_test_negative = (p_test_neg_given_disease * p_disease + 
                          p_test_neg_given_healthy * p_healthy)
        npv = (p_test_neg_given_healthy * p_healthy) / p_test_negative
        
        return {
            'ppv': ppv,
            'npv': npv,
            'p_test_positive': p_test_positive,
            'p_test_negative': p_test_negative,
            'true_positives': p_test_pos_given_disease * p_disease,
            'false_positives': p_test_pos_given_healthy * p_healthy,
            'true_negatives': p_test_neg_given_healthy * p_healthy,
            'false_negatives': p_test_neg_given_disease * p_disease
        }
    
    def create_confusion_matrix(self, population=10000):
        """
        Crea una matriz de confusión simulada
        
        Args:
            population (int): Tamaño de la población simulada
            
        Returns:
            dict: Matriz de confusión
        """
        results = self.calculate_bayes_theorem()
        
        # Calcular cantidades absolutas
        diseased = int(population * self.prevalence)
        healthy = population - diseased
        
        true_positives = int(diseased * self.sensitivity)
        false_negatives = diseased - true_positives
        
        true_negatives = int(healthy * self.specificity)
        false_positives = healthy - true_negatives
        
        return {
            'true_positives': true_positives,
            'false_positives': false_positives,
            'true_negatives': true_negatives,
            'false_negatives': false_negatives,
            'total_positive_tests': true_positives + false_positives,
            'total_negative_tests': true_negatives + false_negatives,
            'total_diseased': diseased,
            'total_healthy': healthy
        }
    
    def plot_bayes_visualization(self):
        """
        Crea visualización interactiva del Teorema de Bayes
        
        Returns:
            plotly.graph_objs.Figure: Figura de Plotly
        """
        results = self.calculate_bayes_theorem()
        confusion = self.create_confusion_matrix()
        
        # Crear subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=(
                'Matriz de Confusión',
                'Teorema de Bayes: Desglose',
                'Valores Predictivos',
                'Comparación: Con vs Sin Enfermedad'
            ),
            specs=[
                [{'type': 'heatmap'}, {'type': 'bar'}],
                [{'type': 'bar'}, {'type': 'pie'}]
            ]
        )
        
        # 1. Matriz de Confusión
        confusion_matrix = [
            [confusion['true_positives'], confusion['false_negatives']],
            [confusion['false_positives'], confusion['true_negatives']]
        ]
        
        fig.add_trace(
            go.Heatmap(
                z=confusion_matrix,
                x=['Predicción: Positivo', 'Predicción: Negativo'],
                y=['Real: Enfermo', 'Real: Sano'],
                text=confusion_matrix,
                texttemplate='%{text}',
                colorscale='RdYlGn_r',
                showscale=False
            ),
            row=1, col=1
        )
        
        # 2. Desglose del Teorema de Bayes
        fig.add_trace(
            go.Bar(
                x=['Verdaderos<br>Positivos', 'Falsos<br>Positivos'],
                y=[results['true_positives'] * 100, results['false_positives'] * 100],
                marker_color=['green', 'red'],
                text=[f"{results['true_positives']*100:.2f}%", 
                      f"{results['false_positives']*100:.2f}%"],
                textposition='auto',
                name='Contribución'
            ),
            row=1, col=2
        )
        
        # 3. Valores Predictivos
        fig.add_trace(
            go.Bar(
                x=['VPP<br>(Valor Predictivo<br>Positivo)', 
                   'VPN<br>(Valor Predictivo<br>Negativo)'],
                y=[results['ppv'] * 100, results['npv'] * 100],
                marker_color=['#3498db', '#2ecc71'],
                text=[f"{results['ppv']*100:.2f}%", f"{results['npv']*100:.2f}%"],
                textposition='auto',
                name='Valores Predictivos'
            ),
            row=2, col=1
        )
        
        # 4. Distribución de tests positivos
        fig.add_trace(
            go.Pie(
                labels=['Verdaderos Positivos<br>(Tienen la enfermedad)', 
                        'Falsos Positivos<br>(No tienen la enfermedad)'],
                values=[confusion['true_positives'], confusion['false_positives']],
                marker_colors=['green', 'red'],
                textinfo='label+percent+value',
                hovertemplate='<b>%{label}</b><br>Cantidad: %{value}<br>Porcentaje: %{percent}<extra></extra>'
            ),
            row=2, col=2
        )
        
        # Actualizar layout
        fig.update_layout(
            title_text=f"Análisis Bayesiano: Sensibilidad={self.sensitivity*100:.0f}%, "
                      f"Especificidad={self.specificity*100:.0f}%, "
                      f"Prevalencia={self.prevalence*100:.2f}%",
            height=800,
            showlegend=False,
            template='plotly_white'
        )
        
        return fig
    
    def explain_paradox(self):
        """
        Genera explicación detallada de la paradoja del falso positivo
        
        Returns:
            dict: Explicación de la paradoja
        """
        results = self.calculate_bayes_theorem()
        confusion = self.create_confusion_matrix()
        
        ppv_percentage = results['ppv'] * 100
        false_positive_rate = (1 - self.specificity) * 100
        
        # Calcular el porcentaje de falsos positivos entre los tests positivos
        total_positives = confusion['total_positive_tests']
        false_positives = confusion['false_positives']
        false_positive_proportion = (false_positives / total_positives * 100) if total_positives > 0 else 0
        
        explanation = {
            'ppv_percentage': ppv_percentage,
            'false_positive_proportion': false_positive_proportion,
            'is_paradox': ppv_percentage < 50,
            'explanation': self._generate_explanation_text(
                ppv_percentage, 
                false_positive_proportion,
                confusion
            )
        }
        
        return explanation
    
    def _generate_explanation_text(self, ppv, fp_proportion, confusion):
        """Genera texto explicativo de la paradoja"""
        
        if ppv < 50:
            paradox_level = "FUERTE"
            message = f"""
            ¡PARADOJA DEL FALSO POSITIVO DETECTADA! 
            
            Aunque la prueba tiene una sensibilidad del {self.sensitivity*100:.0f}% y 
            especificidad del {self.specificity*100:.0f}%, el Valor Predictivo Positivo 
            es solo del {ppv:.2f}%.
            
            Esto significa que de cada 100 personas que dan positivo en la prueba, 
            solo {ppv:.0f} REALMENTE tienen la enfermedad, mientras que 
            {100-ppv:.0f} son FALSOS POSITIVOS.
            
            ¿POR QUÉ OCURRE ESTO?
            
            La clave está en la PREVALENCIA ({self.prevalence*100:.2f}%):
            
            1. En una población de 10,000 personas:
               - Solo {confusion['total_diseased']} tienen la enfermedad (prevalencia baja)
               - {confusion['total_healthy']} están sanos
            
            2. De los {confusion['total_diseased']} enfermos:
               - {confusion['true_positives']} dan positivo (Verdaderos Positivos)
               - {confusion['false_negatives']} dan negativo (Falsos Negativos)
            
            3. De los {confusion['total_healthy']} sanos:
               - {confusion['true_negatives']} dan negativo (Verdaderos Negativos)  
               - {confusion['false_positives']} dan positivo (Falsos Positivos) ← ¡AQUÍ ESTÁ EL PROBLEMA!
            
            4. Total de tests positivos: {confusion['total_positive_tests']}
               - Verdaderos positivos: {confusion['true_positives']} ({ppv:.1f}%)
               - Falsos positivos: {confusion['false_positives']} ({fp_proportion:.1f}%)
            
            CONCLUSIÓN: Cuando la prevalencia es baja, incluso un pequeño porcentaje 
            de falsos positivos en una población grande de personas sanas supera 
            ampliamente a los verdaderos positivos de la pequeña población enferma.
            
            ¡Este es el poder del Teorema de Bayes!
            """
        else:
            paradox_level = "LEVE O AUSENTE"
            message = f"""
            En este escenario, el Valor Predictivo Positivo es {ppv:.2f}%, 
            lo que indica que la mayoría de los tests positivos son correctos.
            
            Esto se debe a que la prevalencia ({self.prevalence*100:.2f}%) es 
            suficientemente alta para que los verdaderos positivos superen a 
            los falsos positivos.
            
            Análisis de población de 10,000 personas:
            - Enfermos: {confusion['total_diseased']} | Sanos: {confusion['total_healthy']}
            - Tests positivos: {confusion['total_positive_tests']}
              · Verdaderos: {confusion['true_positives']} ({ppv:.1f}%)
              · Falsos: {confusion['false_positives']} ({fp_proportion:.1f}%)
            """
        
        return {
            'level': paradox_level,
            'message': message.strip()
        }


def analyze_glucose_as_diagnostic_test(df, threshold=140):
    """
    Analiza la glucosa como prueba diagnóstica para diabetes
    
    Args:
        df (pd.DataFrame): DataFrame con datos de diabetes
        threshold (float): Umbral de glucosa para considerar test positivo
        
    Returns:
        dict: Métricas de la prueba diagnóstica
    """
    # Crear prueba diagnóstica basada en glucosa
    df_copy = df.copy()
    df_copy['test_positive'] = (df_copy['Glucose'] >= threshold).astype(int)
    
    # Calcular métricas
    true_positives = len(df_copy[(df_copy['test_positive'] == 1) & (df_copy['Outcome'] == 1)])
    false_positives = len(df_copy[(df_copy['test_positive'] == 1) & (df_copy['Outcome'] == 0)])
    true_negatives = len(df_copy[(df_copy['test_positive'] == 0) & (df_copy['Outcome'] == 0)])
    false_negatives = len(df_copy[(df_copy['test_positive'] == 0) & (df_copy['Outcome'] == 1)])
    
    # Calcular sensibilidad y especificidad
    sensitivity = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) > 0 else 0
    specificity = true_negatives / (true_negatives + false_positives) if (true_negatives + false_positives) > 0 else 0
    
    # Prevalencia real en el dataset
    prevalence = df['Outcome'].mean()
    
    # VPP y VPN
    ppv = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
    npv = true_negatives / (true_negatives + false_negatives) if (true_negatives + false_negatives) > 0 else 0
    
    return {
        'threshold': threshold,
        'sensitivity': sensitivity,
        'specificity': specificity,
        'prevalence': prevalence,
        'ppv': ppv,
        'npv': npv,
        'confusion_matrix': {
            'true_positives': true_positives,
            'false_positives': false_positives,
            'true_negatives': true_negatives,
            'false_negatives': false_negatives
        }
    }