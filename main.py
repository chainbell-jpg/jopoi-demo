import streamlit as st
import pandas as pd

st.set_page_config(page_title="Jopói - Sistema Integral", layout="wide")

st.title("🛡️ Jopói - Centro de Control y Ecosistema de Apoyo")

# Pestañas principales para separar Operaciones de la Bolsa de Trabajo
tab_telemetria, tab_marketplace = st.tabs([
    "🚨 Monitoreo & Telemetría (PAP)",
    "💼 Bolsa de Trabajo & Red de Especialistas"
])

# ==========================================
# PESTAÑA 1: TELEMETRÍA Y OPERACIONES
# ==========================================
with tab_telemetria:
    st.subheader("Monitoreo en tiempo real de atención en crisis (PAP)")

    # Métricas Principales
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Llamadas Hoy", "24", "+5 la última hora")
    col2.metric("Tiempo Resp. Promedio", "1.2 min", "-30 seg")
    col3.metric("Casos Derivados (DNA/SLIM)", "8", "100% efectividad")
    col4.metric("Voluntarios Activos", "12", "En turno noche")

    st.markdown("---")

    st.write("### 🚨 Registro de Intervenciones y Pagos (Telegram Ops)")

    datos_telemetria = {
        "ID Caso": ["#1042", "#1043", "#1044", "#1045"],
        "Tipo de Crisis": ["Ansiedad / Pánico", "Violencia Intrafamiliar", "Contención Emocional", "Consulta General"],
        "Duración": ["18 min", "42 min (Nocturno)", "25 min", "10 min"],
        "Estipendio Calculado": ["1.00 Bs", "3.00 Bs", "1.00 Bs", "0.00 Bs"],
        "Calificación Usuario": ["⭐⭐⭐⭐⭐", "⭐⭐⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"],
        "Estado": ["Cerrado", "Derivado a SLIM", "Cerrado", "Cerrado"]
    }

    df_ops = pd.DataFrame(datos_telemetria)
    st.dataframe(df_ops, use_container_width=True)
    st.success("● Sistema de Dispatch vía Telegram y llamadas seguras activo.")

# ==========================================
# PESTAÑA 2: BOLSA DE TRABAJO & MARKETPLACE
# ==========================================
with tab_marketplace:
    st.subheader("Bolsa de Trabajo y Red Profesional de Acompañamiento")
    st.caption("Conexión con profesionales verificados para seguimiento legal, psicológico y de traducción.")

    # Métricas del Marketplace (Sostenibilidad / Take-rate)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Profesionales Verificados", "48", "+6 esta semana")
    m2.metric("Consultas Agendadas", "112", "Este mes")
    m3.metric("Comisión Generada (Take-rate)", "840 Bs", "Fondo de sostenibilidad")
    m4.metric("Satisfacción Promedio", "4.9 / 5.0", "Auditoría activa")

    st.markdown("---")

    # Filtros de búsqueda
    col_f1, col_f2, col_f3 = st.columns([2, 2, 2])
    with col_f1:
        categoria = st.selectbox(
            "Categoría Profesional",
            ["Todos", "Psicólogos / Terapeutas", "Peritos Forenses", "Intérpretes y Traductores", "Abogados"]
        )
    with col_f2:
        especialidad = st.selectbox(
            "Especialidad / Idioma",
            ["Todas", "Violencia de Género", "Aymara / Quechua", "Lengua de Señas (LSO)", "Derecho de Familia",
             "Psicología Infantil"]
        )
    with col_f3:
        modalidad = st.selectbox("Modalidad de Atención",
                                 ["Todas", "Tarifa Social / Pro-bono", "Consulta Privada (Tarifa Normal)"])

    # Datos de los perfiles profesionales
    profesionales = [
        {
            "Nombre": "Dra. Valeria Mamani",
            "Rol": "Psicóloga / Terapeuta",
            "Especialidad": "Trauma, Violencia de Género y Psicología Clínica",
            "Idiomas": "Español, Aymara",
            "Tarifa": "80 Bs / sesión (Tarifa Social)",
            "Calificación": "⭐⭐⭐⭐⭐ (4.9)",
            "Estado": "✓ Verificado por Jopói"
        },
        {
            "Nombre": "Lic. Roberto Carlos Choque",
            "Rol": "Intérprete y Traductor",
            "Especialidad": "Lengua de Señas Boliviana (LSO) y Peritaje Judicial",
            "Idiomas": "LSO, Español",
            "Tarifa": "50 Bs / hora",
            "Calificación": "⭐⭐⭐⭐⭐ (5.0)",
            "Estado": "✓ Verificado por Jopói"
        },
        {
            "Nombre": "Dr. Fernando Gutierrez",
            "Rol": "Abogado",
            "Especialidad": "Derecho de Familia, Medidas de Protección y SLIM",
            "Idiomas": "Español, Quechua",
            "Tarifa": "Atención Pro-bono / Social",
            "Calificación": "⭐⭐⭐⭐⭐ (4.8)",
            "Estado": "✓ Verificado por Jopói"
        },
        {
            "Nombre": "Lic. Elena Quispe",
            "Rol": "Perito Forense",
            "Especialidad": "Evaluación Psicológica Forense para Procesos Penales",
            "Idiomas": "Español, Aymara",
            "Tarifa": "120 Bs / dictamen",
            "Calificación": "⭐⭐⭐⭐⭐ (4.9)",
            "Estado": "✓ Verificado por Jopói"
        }
    ]

    # Renderizar Tarjetas de Profesionales
    st.write("### 👥 Perfiles Disponibles")

    for prof in profesionales:
        with st.container():
            c1, c2, c3 = st.columns([3, 2, 1])
            with c1:
                st.markdown(f"#### {prof['Nombre']} — *{prof['Rol']}*")
                st.write(f"**Especialidad:** {prof['Especialidad']}")
                st.write(f"🌐 **Idiomas:** {prof['Idiomas']}")
            with c2:
                st.write(f"💳 **Tarifa:** {prof['Tarifa']}")
                st.write(f"⭐ **Valoración:** {prof['Calificación']}")
                st.caption(f"🛡️ {prof['Estado']}")
            with c3:
                st.write("")
                st.button("Agendar Cita", key=prof['Nombre'])
            st.markdown("---")