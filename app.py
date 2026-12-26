
import streamlit as st
import pandas as pd
import joblib

# Configuración de la aplicación
st.set_page_config(
    page_title="CRM Analytics",
    page_icon="📊",
    layout="wide"
)

@st.cache_resource
def cargar_modelo():
    return joblib.load("modelo_churn.pkl")

modelo = cargar_modelo()

# Encabezado
st.title("📊 CRM Analytics")
st.subheader("Predicción de abandono de clientes")

st.write(
    "Herramienta de apoyo a la toma de decisiones "
    "para estrategias de CRM y retención."
)

# Indicadores del modelo
st.markdown("### Desempeño del modelo Random Forest")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Accuracy", "76,37 %")
c2.metric("Recall", "70,59 %")
c3.metric("F1-score", "0,6132")
c4.metric("ROC-AUC", "0,8378")

st.divider()

# Información del cliente
st.header("Características del cliente")

col1, col2, col3 = st.columns(3)

with col1:

    st.subheader("Perfil del cliente")

    gender = st.selectbox(
        "Género",
        ["Female", "Male"]
    )

    SeniorCitizen = st.selectbox(
        "Adulto mayor",
        [0, 1],
        format_func=lambda x: "Sí" if x else "No"
    )

    Partner = st.selectbox(
        "Tiene pareja", ["No", "Yes"]
    )

    Dependents = st.selectbox(
        "Tiene dependientes", ["No", "Yes"]
    )

    tenure = st.slider(
        "Antigüedad en meses", 0, 72, 12
    )

    Contract = st.selectbox(
        "Tipo de contrato",
        ["Month-to-month", "One year", "Two year"]
    )

with col2:

    st.subheader("Servicios contratados")

    PhoneService = st.selectbox(
        "Servicio telefónico", ["Yes", "No"]
    )

    if PhoneService == "No":
        MultipleLines = "No phone service"
    else:
        MultipleLines = st.selectbox(
            "Líneas múltiples", ["No", "Yes"]
        )

    InternetService = st.selectbox(
        "Servicio de internet",
        ["DSL", "Fiber optic", "No"]
    )

    servicios = {
        "OnlineSecurity": "Seguridad en línea",
        "OnlineBackup": "Copias de seguridad",
        "DeviceProtection": "Protección de dispositivos",
        "TechSupport": "Soporte técnico",
        "StreamingTV": "Streaming TV",
        "StreamingMovies": "Streaming de películas"
    }

    valores_servicios = {}

    for variable, etiqueta in servicios.items():

        if InternetService == "No":
            valores_servicios[variable] = (
                "No internet service"
            )
        else:
            valores_servicios[variable] = (
                st.selectbox(
                    etiqueta,
                    ["No", "Yes"]
                )
            )

with col3:

    st.subheader("Facturación y pagos")

    PaperlessBilling = st.selectbox(
        "Facturación electrónica", ["Yes", "No"]
    )

    PaymentMethod = st.selectbox(
        "Método de pago",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )

    MonthlyCharges = st.number_input(
        "Cargo mensual",
        min_value=18.25,
        max_value=118.75,
        value=65.0
    )

    TotalCharges = st.number_input(
        "Cargos acumulados",
        min_value=0.0,
        max_value=8684.80,
        value=0.0 if tenure == 0 else
        round(MonthlyCharges * tenure, 2)
        if MonthlyCharges * tenure <= 8684.80
        else 8684.80,
        disabled=(tenure == 0)
    )

    if tenure == 0:
        TotalCharges = 0.0

# Ingeniería de características
TotalServices = (
    int(PhoneService == "Yes")
    + int(MultipleLines == "Yes")
    + int(InternetService != "No")
    + sum(
        valor == "Yes"
        for valor in valores_servicios.values()
    )
)

if tenure <= 12:
    TenureGroup = "0-12 meses"
elif tenure <= 24:
    TenureGroup = "13-24 meses"
elif tenure <= 48:
    TenureGroup = "25-48 meses"
else:
    TenureGroup = "49 meses o más"

HasAutomaticPayment = int(
    PaymentMethod in [
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
)

# Construcción del registro
cliente = pd.DataFrame([{
    "gender": gender,
    "SeniorCitizen": SeniorCitizen,
    "Partner": Partner,
    "Dependents": Dependents,
    "tenure": tenure,
    "PhoneService": PhoneService,
    "MultipleLines": MultipleLines,
    "InternetService": InternetService,
    **valores_servicios,
    "Contract": Contract,
    "PaperlessBilling": PaperlessBilling,
    "PaymentMethod": PaymentMethod,
    "MonthlyCharges": MonthlyCharges,
    "TotalCharges": TotalCharges,
    "TotalServices": TotalServices,
    "TenureGroup": TenureGroup,
    "HasAutomaticPayment": HasAutomaticPayment
}])

# Orden original de las características
cliente = cliente[
    modelo.feature_names_in_
]

st.divider()

# Predicción
if st.button(
    "Predecir abandono",
    type="primary",
    use_container_width=True
):

    probabilidad = modelo.predict_proba(
        cliente
    )[0, 1]

    prediccion = modelo.predict(cliente)[0]

    st.header("Resultado de la predicción")

    r1, r2 = st.columns(2)

    with r1:

        st.metric(
            "Probabilidad estimada de abandono",
            f"{probabilidad:.2%}"
        )

        st.progress(float(probabilidad))

        if prediccion == 1:
            st.error("Predicción: Abandona")
        else:
            st.success("Predicción: Permanece")

        if probabilidad >= 0.70:
            st.error("Nivel de riesgo: Alto")
        elif probabilidad >= 0.40:
            st.warning("Nivel de riesgo: Medio")
        else:
            st.success("Nivel de riesgo: Bajo")

    with r2:

        st.subheader("Recomendaciones de retención")

        if Contract == "Month-to-month":
            st.write(
                "• Evaluar beneficios por permanencia."
            )

        if tenure <= 12:
            st.write(
                "• Realizar seguimiento personalizado "
                "durante los primeros meses."
            )

        if valores_servicios["TechSupport"] == "No":
            st.write(
                "• Ofrecer acompañamiento técnico."
            )

        if valores_servicios["OnlineSecurity"] == "No":
            st.write(
                "• Evaluar beneficios de seguridad en línea."
            )

        if HasAutomaticPayment == 0:
            st.write(
                "• Facilitar la adopción del pago automático."
            )

        st.write(
            "• Evaluar periódicamente la satisfacción "
            "del cliente."
        )

    with st.expander("Ver datos procesados del cliente"):
        st.dataframe(cliente)

st.divider()

st.caption(
    "ACA 1 | Aprendizaje Automático | "
    "IBM Telco Customer Churn"
)

st.caption(
    "Las predicciones son estimaciones del modelo "
    "y no garantizan el comportamiento futuro."
)
