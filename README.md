

Aplicación web interactiva que explora dos conceptos fundamentales de la estadística: **la Paradoja del Falso Positivo** (teorema de Bayes) y la **comparación entre inferencia paramétrica y no paramétrica**, utilizando datos reales de diabetes.

---

## 🎯 Características Principales

### 📈 Parte 1: Paradoja del Falso Positivo
- **Exploración interactiva** del Teorema de Bayes
- Análisis de sensibilidad, especificidad y prevalencia
- Visualización de matrices de confusión
- Aplicación práctica con datos de glucosa
- Detección automática de paradojas en pruebas diagnósticas

### 📊 Parte 2: Inferencia Paramétrica vs No Paramétrica
- **Comparación exhaustiva** entre ambos enfoques estadísticos
- Análisis con Bootstrap (10,000 remuestras)
- Kernel Density Estimation (KDE)
- Tests de normalidad (Shapiro-Wilk, Kolmogorov-Smirnov)
- Intervalos de confianza para media y desviación estándar
- Recomendaciones automáticas basadas en supuestos estadísticos

---

## 🚀 Tecnologías Utilizadas

### Backend
- **Python 3.8+**
- **Flask 3.0+** - Framework web
- **NumPy** - Computación numérica
- **Pandas** - Análisis de datos
- **SciPy** - Estadística científica
- **Scikit-learn** - Machine Learning y Bootstrap

### Frontend
- **Bootstrap 5.3** - Framework CSS
- **Plotly.js** - Visualizaciones interactivas
- **Font Awesome** - Iconografía
- **JavaScript ES6+** - Interactividad

### Dataset
- **Pima Indians Diabetes Database** (768 registros)
- Variables: Glucosa, IMC, Edad, Embarazos, Presión Arterial, etc.
- Fuente: [Kaggle](https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database)

---

## 📦 Instalación

### Prerequisitos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Navegador web moderno (Chrome, Firefox, Edge, Safari)

### Paso 1: Clonar el repositorio
```bash
git clone https://github.com/Yerson-lang/bayesian_diabetes_app.git
cd bayesian_diabetes_app
```

### Paso 2: Crear entorno virtual (recomendado)
```bash
python -m venv venv
venv\Scripts\activate


### Paso 3: Instalar dependencias
```bash
pip install -r requirements.txt
```

### Paso 4: Ejecutar la aplicación
```bash
python app.py
```

### Paso 5: Abrir en el navegador
```
http://127.0.0.1:5000
```

---

## 📁 Estructura del Proyecto

```
bayesian_diabetes_app/
│
├── app.py                          # Aplicación principal Flask
├── requirements.txt                # Dependencias del proyecto
├── README.md                       # Este archivo
│
├── data/
│   └── diabetes.csv                # Dataset de diabetes
│
├── static/
│   ├── css/
│   │   ├── styles.css              # Estilos personalizados
│   │   └── fix_titulos_y_subtitulos.css  # Correcciones de estilo
│   │
│   ├── js/
│   │   ├── main.js                 # Funciones globales
│   │   ├── parte1.js               # Lógica Parte 1 (Bayes)
│   │   └── parte2.js               # Lógica Parte 2 (Inferencia)
│   │
│   └── img/
│       └── logo.png                # Logo de la aplicación
│
├── templates/
│   ├── base.html                   # Plantilla base
│   ├── index.html                  # Página de inicio
│   ├── parte1.html                 # Página Parte 1
│   └── parte2.html                 # Página Parte 2
│
└── utils/
    ├── __init__.py
    ├── bayesian_analyzer.py        # Análisis bayesiano
    └── statistical_inference.py    # Inferencia estadística
```

---

## 🎓 Conceptos Teóricos

### Teorema de Bayes

El teorema de Bayes permite calcular la probabilidad de tener una enfermedad dado un test positivo:

```
P(Enfermo|Test+) = [P(Test+|Enfermo) × P(Enfermo)] / P(Test+)
```

**Donde:**
- `P(Enfermo|Test+)`: Valor Predictivo Positivo (VPP)
- `P(Test+|Enfermo)`: Sensibilidad del test
- `P(Enfermo)`: Prevalencia de la enfermedad
- `P(Test+)`: Probabilidad total de test positivo

### Paradoja del Falso Positivo

Ocurre cuando un test con alta sensibilidad y especificidad produce más **falsos positivos** que **verdaderos positivos** debido a una **baja prevalencia** de la enfermedad.

**Ejemplo:**
- Sensibilidad: 95%
- Especificidad: 98%
- Prevalencia: 1%
- **Resultado:** Solo el 32% de los tests positivos son verdaderos positivos

### Inferencia Paramétrica vs No Paramétrica

| Aspecto | Paramétrica | No Paramétrica |
|---------|-------------|----------------|
| **Supuestos** | Asume distribución (ej: Normal) | No asume distribución |
| **Métodos** | t de Student, Chi-cuadrado | Bootstrap, KDE |
| **Ventajas** | Mayor poder estadístico | Robusta ante outliers |
| **Desventajas** | Sensible a supuestos | Menos eficiente si hay normalidad |
| **Uso** | Datos normales | Datos no normales o pequeñas muestras |

---

## 🔬 Casos de Uso

### 1. Educación
- Enseñanza de estadística inferencial
- Demostración de conceptos bayesianos
- Análisis de datos reales en salud

### 2. Investigación
- Evaluación de pruebas diagnósticas
- Comparación de métodos estadísticos
- Análisis exploratorio de datos

### 3. Clínica
- Interpretación de resultados de laboratorio
- Decisiones diagnósticas informadas
- Comunicación de riesgo a pacientes

---

## 📊 API Endpoints

### POST `/api/bayes/calculate`
Calcula análisis bayesiano para pruebas diagnósticas.

**Request:**
```json
{
  "sensitivity": 0.95,
  "specificity": 0.98,
  "prevalence": 0.01
}
```

**Response:**
```json
{
  "success": true,
  "results": {
    "ppv": 0.3236,
    "npv": 0.9995,
    "accuracy": 0.9799
  },
  "confusion_matrix": {...},
  "explanation": {...},
  "graph": "..."
}
```

### POST `/api/glucose/diagnostic`
Analiza diagnóstico de diabetes basado en glucosa.

**Request:**
```json
{
  "threshold": 140
}
```

### POST `/api/inference/compare`
Compara inferencia paramétrica vs no paramétrica.

**Request:**
```json
{
  "outcome": "all",
  "confidence_level": 0.95
}
```

---

## 🎨 Capturas de Pantalla

### Página Principal
![Home](screenshots/home.png)

### Parte 1: Paradoja del Falso Positivo
![Parte 1](screenshots/parte1.png)

### Parte 2: Inferencia Estadística
![Parte 2](screenshots/parte2.png)

---

## 🧪 Testing

```bash
# Ejecutar tests (cuando estén implementados)
pytest tests/

# Con cobertura
pytest --cov=utils tests/
```

---

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add: amazing feature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

---

## 📝 Roadmap

- [ ] Agregar más datasets médicos
- [ ] Implementar tests unitarios
- [ ] Agregar autenticación de usuarios
- [ ] Exportar reportes en PDF
- [ ] Implementar análisis multivariado
- [ ] Agregar más métodos no paramétricos
- [ ] Dashboard de comparación de múltiples tests
- [ ] API REST documentada con Swagger

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo [LICENSE](LICENSE) para más detalles.

---

## 👨‍💻 Autor

**Yerson Cuevas**
- Email: yersoncuevas465@gmail.com
- GitHub: [@Yerson-langcon](https://github.com/Yerson-langcon)

---

## 🙏 Agradecimientos

- Dataset de diabetes: [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/diabetes)
- Inspiración estadística: Documentación de SciPy y scikit-learn
- Comunidad de Flask y Python por las excelentes herramientas

---

## 📚 Referencias

1. **Bayes, T.** (1763). An Essay towards solving a Problem in the Doctrine of Chances.
2. **Efron, B.** (1979). Bootstrap methods: another look at the jackknife. *The Annals of Statistics*, 7(1), 1-26.
3. **Shapiro, S. S., & Wilk, M. B.** (1965). An analysis of variance test for normality. *Biometrika*, 52(3-4), 591-611.
4. **Silverman, B. W.** (1986). Density Estimation for Statistics and Data Analysis. Chapman and Hall.

---

## ⚠️ Disclaimer

Esta aplicación es **únicamente con fines educativos y de investigación**. No debe utilizarse como herramienta de diagnóstico médico real. Siempre consulte a un profesional de la salud calificado para decisiones médicas.

---

## 📞 Soporte

Si encuentras algún bug o tienes sugerencias:
- Abre un [Issue](https://github.com/Yerson-lang/bayesian_diabetes_app/issues)
- Contacta al autor: yersoncuevas465@gmail.com

---

**⭐ Si este proyecto te fue útil, considera darle una estrella en GitHub!**

---

*Desarrollado con ❤️ usando Python y Flask*