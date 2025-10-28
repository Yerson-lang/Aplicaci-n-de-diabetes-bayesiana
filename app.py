"""
Aplicación Flask para Análisis Bayesiano y Estadístico de Diabetes
VERSIÓN CORREGIDA - Sin errores 404 ni 400
"""

from flask import Flask, render_template, jsonify, request
import pandas as pd
import numpy as np
import plotly
import json
from utils.bayesian_analyzer import BayesianAnalyzer, analyze_glucose_as_diagnostic_test
from utils.statistical_inference import StatisticalInference, analyze_glucose_distribution

app = Flask(__name__)
app.config['SECRET_KEY'] = 'bayesian_diabetes_secret_key_2025_fixed'
app.config['JSON_AS_ASCII'] = False

# Cargar dataset
try:
    df = pd.read_csv('data/diabetes.csv')
    print(f"✅ Dataset cargado correctamente: {len(df)} filas")
except Exception as e:
    print(f"❌ Error al cargar dataset: {e}")
    df = None

# ============================================
# RUTAS PRINCIPALES
# ============================================

@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html')


@app.route('/parte1')
def parte1():
    """Página de la Parte 1: Paradoja del Falso Positivo"""
    return render_template('parte1.html')


@app.route('/parte2')
def parte2():
    """Página de la Parte 2: Inferencia Paramétrica vs No Paramétrica"""
    return render_template('parte2.html')


# ============================================
# API ENDPOINTS - PARTE 1
# ============================================

@app.route('/api/bayes/calculate', methods=['POST'])
def calculate_bayes():
    """
    Calcula el Teorema de Bayes con parámetros personalizados
    """
    try:
        data = request.get_json()
        
        sensitivity = float(data.get('sensitivity', 0.95))
        specificity = float(data.get('specificity', 0.98))
        prevalence = float(data.get('prevalence', 0.01))
        
        # Crear analizador bayesiano
        analyzer = BayesianAnalyzer(sensitivity, specificity, prevalence)
        
        # Calcular resultados
        results = analyzer.calculate_bayes_theorem()
        confusion = analyzer.create_confusion_matrix(10000)
        explanation = analyzer.explain_paradox()
        
        # Generar gráfico
        fig = analyzer.plot_bayes_visualization()
        graph_json = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
        
        return jsonify({
            'success': True,
            'results': results,
            'confusion_matrix': confusion,
            'explanation': explanation,
            'graph': graph_json
        })
    
    except Exception as e:
        print(f"❌ Error en calculate_bayes: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


@app.route('/api/glucose/diagnostic', methods=['POST'])
def glucose_diagnostic():
    """
    Analiza la glucosa como prueba diagnóstica
    """
    try:
        if df is None:
            raise Exception("Dataset no cargado")
            
        data = request.get_json()
        threshold = float(data.get('threshold', 140))
        
        # Analizar glucosa como test diagnóstico
        results = analyze_glucose_as_diagnostic_test(df, threshold)
        
        # Crear analizador bayesiano con los resultados
        analyzer = BayesianAnalyzer(
            results['sensitivity'],
            results['specificity'],
            results['prevalence']
        )
        
        # Generar visualización
        fig = analyzer.plot_bayes_visualization()
        graph_json = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
        
        # Explicación de la paradoja
        explanation = analyzer.explain_paradox()
        
        return jsonify({
            'success': True,
            'results': results,
            'explanation': explanation,
            'graph': graph_json
        })
    
    except Exception as e:
        print(f"❌ Error en glucose_diagnostic: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


@app.route('/api/dataset/info')
def dataset_info():
    """
    Información del dataset
    """
    try:
        if df is None:
            raise Exception("Dataset no cargado")
            
        info = {
            'total_samples': int(len(df)),
            'features': list(df.columns),
            'diabetes_cases': int(df['Outcome'].sum()),
            'no_diabetes_cases': int((df['Outcome'] == 0).sum()),
            'prevalence': float(df['Outcome'].mean()),
            'glucose_stats': {
                'mean': float(df['Glucose'].mean()),
                'median': float(df['Glucose'].median()),
                'std': float(df['Glucose'].std()),
                'min': float(df['Glucose'].min()),
                'max': float(df['Glucose'].max())
            }
        }
        
        return jsonify({
            'success': True,
            'data': info
        })
    
    except Exception as e:
        print(f"❌ Error en dataset_info: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


# ============================================
# API ENDPOINTS - PARTE 2
# ============================================

@app.route('/api/inference/compare', methods=['POST'])
def compare_inference():
    """
    Compara inferencia paramétrica vs no paramétrica
    """
    try:
        if df is None:
            raise Exception("Dataset no cargado")
            
        data = request.get_json()
        if data is None:
            data = {}
            
        outcome_filter = data.get('outcome', 'all')  # 'all', 'diabetes', 'no_diabetes'
        confidence_level = float(data.get('confidence_level', 0.95))
        
        print(f"📊 Análisis solicitado: outcome={outcome_filter}, confidence={confidence_level}")
        
        # Filtrar datos según outcome
        if outcome_filter == 'diabetes':
            glucose_data = df[df['Outcome'] == 1]['Glucose'].values
        elif outcome_filter == 'no_diabetes':
            glucose_data = df[df['Outcome'] == 0]['Glucose'].values
        else:
            glucose_data = df['Glucose'].values
        
        print(f"📊 Datos filtrados: {len(glucose_data)} muestras")
        
        # Crear analizador
        analyzer = StatisticalInference(glucose_data, confidence_level)
        
        # Obtener comparación completa
        comparison = analyzer.compare_methods()
        
        # Generar visualización
        fig = analyzer.plot_comparison()
        graph_json = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
        
        # Generar reporte
        report = analyzer.generate_report()
        
        # Convertir arrays numpy a listas para JSON
        def convert_numpy(obj):
            if isinstance(obj, np.ndarray):
                return obj.tolist()
            elif isinstance(obj, np.integer):
                return int(obj)
            elif isinstance(obj, np.floating):
                return float(obj)
            elif isinstance(obj, dict):
                return {k: convert_numpy(v) for k, v in obj.items()}
            elif isinstance(obj, list):
                return [convert_numpy(item) for item in obj]
            return obj
        
        comparison = convert_numpy(comparison)
        report = convert_numpy(report)
        
        print("✅ Análisis completado correctamente")
        
        return jsonify({
            'success': True,
            'comparison': comparison,
            'report': report,
            'graph': graph_json
        })
    
    except Exception as e:
        print(f"❌ Error en compare_inference: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


@app.route('/api/inference/detailed_analysis')
def detailed_analysis():
    """
    Análisis detallado de glucosa con ambos métodos
    """
    try:
        if df is None:
            raise Exception("Dataset no cargado")
            
        # Análisis completo
        full_report = analyze_glucose_distribution(df)
        
        return jsonify({
            'success': True,
            'report': full_report
        })
    
    except Exception as e:
        print(f"❌ Error en detailed_analysis: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


# ============================================
# ERROR HANDLERS - CORREGIDOS
# ============================================

@app.errorhandler(404)
def not_found(error):
    """Manejo de errores 404 sin template"""
    return jsonify({
        'success': False,
        'error': 'Página no encontrada'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Manejo de errores 500 sin template"""
    return jsonify({
        'success': False,
        'error': 'Error interno del servidor'
    }), 500


# ============================================
# MAIN
# ============================================

if __name__ == '__main__':
    print("🚀 Iniciando aplicación Flask...")
    print(f"📂 Dataset: {'✅ Cargado' if df is not None else '❌ Error'}")
    app.run(debug=True, host='0.0.0.0', port=5000)