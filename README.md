# Predicción de abandono de clientes — CRM Analytics

## ACA 1 — Aprendizaje Automático

### Descripción del proyecto

Desarrollo de una solución predictiva orientada a identificar clientes con riesgo de abandono y apoyar la toma de decisiones en estrategias de CRM y retención.

### Conjunto de datos

IBM Telco Customer Churn — Kaggle.

- 7.043 clientes.
- 21 variables originales.
- 3 características adicionales.
- 26,54 % de abandono.

### Metodología

1. Obtención y comprensión de los datos.
2. Limpieza y análisis exploratorio (EDA).
3. Ingeniería de características.
4. Preprocesamiento de datos.
5. Entrenamiento y optimización de modelos.
6. Evaluación comparativa.
7. Implementación en Streamlit.

### Modelos evaluados

- Regresión Logística.
- Random Forest.
- Red neuronal MLP.

### Resultados del modelo seleccionado

Random Forest fue seleccionado mediante validación cruzada utilizando F1-score como criterio de optimización.

| Métrica | Resultado en prueba |
|---|---:|
| Accuracy | 76,37 % |
| Precision | 54,21 % |
| Recall | 70,59 % |
| F1-score | 0,6132 |
| ROC-AUC | 0,8378 |

### Tecnologías utilizadas

Python, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, Joblib, Google Colab y Streamlit.

### Ejecución de la aplicación

Instalar las dependencias:

`pip install -r requirements.txt`

Ejecutar la aplicación:

`streamlit run app.py`

### Aplicación interactiva

Enlace público: La aplicación CRM Analytics se encuentra desplegada en Streamlit Community Cloud y permite estimar el riesgo de abandono de clientes mediante el modelo Random Forest.

[Acceder a CRM Analytics](https://aca1-crm-customer-churn.streamlit.app/)

### Video de sustentación

[Ver video de sustentación en YouTube](https://www.youtube.com/watch?v=evRm8WsJAco)
