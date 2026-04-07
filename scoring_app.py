import streamlit as st

st.set_page_config(
    page_title="Motor de Scoring Crediticio",
    page_icon="📊",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@300;400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.main { background-color: #0f0f0f; }
.block-container { padding-top: 2rem; padding-bottom: 2rem; max-width: 680px; }

h1 { font-family: 'DM Mono', monospace !important; font-size: 1.4rem !important; font-weight: 500 !important; color: #e8e8e8 !important; letter-spacing: -0.02em; }
p, label, .stSelectbox label, .stNumberInput label { color: #888 !important; font-size: 0.85rem !important; }

.stSelectbox > div > div, .stNumberInput > div > div > input {
    background-color: #1a1a1a !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 6px !important;
    color: #e8e8e8 !important;
    font-family: 'DM Sans', sans-serif !important;
}

.stButton > button {
    background-color: #e8e8e8 !important;
    color: #0f0f0f !important;
    border: none !important;
    border-radius: 6px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    width: 100% !important;
    padding: 0.6rem !important;
    letter-spacing: 0.05em !important;
    margin-top: 0.5rem;
}
.stButton > button:hover { background-color: #ffffff !important; }

.score-card {
    background: #1a1a1a;
    border: 1px solid #2a2a2a;
    border-radius: 10px;
    padding: 1.5rem;
    margin-top: 1.5rem;
}
.score-number {
    font-family: 'DM Mono', monospace;
    font-size: 3.5rem;
    font-weight: 500;
    line-height: 1;
    margin-bottom: 0.25rem;
}
.score-label {
    font-size: 0.78rem;
    color: #555;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 1rem;
}
.badge {
    display: inline-block;
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    padding: 4px 10px;
    border-radius: 4px;
    margin-bottom: 1.2rem;
}
.factor-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin: 1rem 0;
}
.factor-box {
    background: #111;
    border: 1px solid #222;
    border-radius: 6px;
    padding: 10px 12px;
}
.factor-name {
    font-size: 0.72rem;
    color: #555;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-bottom: 4px;
}
.factor-value {
    font-family: 'DM Mono', monospace;
    font-size: 0.85rem;
    color: #ccc;
}
.rec-text {
    font-size: 0.83rem;
    color: #666;
    line-height: 1.7;
    border-top: 1px solid #222;
    padding-top: 1rem;
    margin-top: 0.5rem;
}
.dot {
    display: inline-block;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    margin-right: 6px;
    vertical-align: middle;
}
</style>
""", unsafe_allow_html=True)


def calcular_score(ingresos, deudas, historial, antiguedad, empleo, edad):
    score = 300

    ratio = deudas / ingresos if ingresos > 0 else 1
    if ratio < 0.10:
        ratio_score = 200
    elif ratio < 0.20:
        ratio_score = 170
    elif ratio < 0.35:
        ratio_score = 120
    elif ratio < 0.50:
        ratio_score = 60
    else:
        ratio_score = 0
    score += ratio_score

    hist_map = {
        "Excelente — sin atrasos": 220,
        "Bueno — 1 atraso leve": 160,
        "Regular — varios atrasos": 80,
        "Malo — deudas impagas": 10,
        "Sin historial": 100
    }
    score += hist_map.get(historial, 0)

    ant_map = {
        "Más de 5 años": 120,
        "Entre 2 y 5 años": 90,
        "Entre 6 meses y 2 años": 50,
        "Menos de 6 meses / Desempleado": 0
    }
    score += ant_map.get(antiguedad, 0)

    emp_map = {
        "Relación de dependencia": 80,
        "Autónomo / Freelance": 50,
        "Negocio propio": 60,
        "Trabajo informal": 10
    }
    score += emp_map.get(empleo, 0)

    if 25 <= edad <= 55:
        score += 30
    elif edad > 55:
        score += 15
    else:
        score += 5

    return min(850, max(300, round(score))), ratio


def get_nivel(score):
    if score >= 750:
        return "EXCELENTE", "#6ee7a0", "#0d2b1a"
    elif score >= 620:
        return "BUENO", "#7dd3f8", "#0a1f2e"
    elif score >= 500:
        return "REGULAR", "#fcd34d", "#2b1f05"
    else:
        return "ALTO RIESGO", "#f87171", "#2b0a0a"


def get_recomendacion(score):
    if score >= 750:
        return "Perfil de bajo riesgo. Candidato apto para créditos con tasas preferenciales y montos elevados. Se recomienda aprobación automática."
    elif score >= 620:
        return "Perfil estable con riesgo moderado-bajo. Apto para créditos estándar. Se sugiere verificación de ingresos y seguimiento trimestral."
    elif score >= 500:
        return "Perfil con señales de riesgo moderado. Crédito posible con garantías adicionales o co-deudor. Revisar historial en detalle."
    else:
        return "Perfil de alto riesgo crediticio. No se recomienda aprobación sin mejora en historial o reducción de deuda. Considerar productos alternativos."


# --- UI ---

st.markdown("# motor de scoring crediticio")
st.markdown("Evaluación de riesgo basada en perfil financiero y comportamiento")
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    ingresos = st.number_input("Ingresos mensuales ($)", min_value=0, step=1000, placeholder="Ej: 150000")
    historial = st.selectbox("Historial crediticio", [
        "", "Excelente — sin atrasos", "Bueno — 1 atraso leve",
        "Regular — varios atrasos", "Malo — deudas impagas", "Sin historial"
    ])
    empleo = st.selectbox("Tipo de empleo", [
        "", "Relación de dependencia", "Autónomo / Freelance",
        "Negocio propio", "Trabajo informal"
    ])

with col2:
    deudas = st.number_input("Deudas mensuales ($)", min_value=0, step=1000, placeholder="Ej: 20000")
    antiguedad = st.selectbox("Antigüedad laboral", [
        "", "Más de 5 años", "Entre 2 y 5 años",
        "Entre 6 meses y 2 años", "Menos de 6 meses / Desempleado"
    ])
    edad = st.number_input("Edad", min_value=18, max_value=80, step=1, placeholder="Ej: 30")

calcular = st.button("CALCULAR SCORE →")

if calcular:
    if not ingresos or not historial or not antiguedad or not empleo or not edad:
        st.warning("Completá todos los campos para calcular el score.")
    else:
        score, ratio = calcular_score(ingresos, deudas, historial, antiguedad, empleo, int(edad))
        nivel, color_nivel, bg_nivel = get_nivel(score)
        recomendacion = get_recomendacion(score)
        pct = round(((score - 300) / 550) * 100)

        ratio_label = "Bajo" if ratio < 0.2 else "Moderado" if ratio < 0.4 else "Alto"
        ratio_color = "#6ee7a0" if ratio < 0.2 else "#fcd34d" if ratio < 0.4 else "#f87171"

        hist_color_map = {
            "Excelente — sin atrasos": "#6ee7a0",
            "Bueno — 1 atraso leve": "#7dd3f8",
            "Regular — varios atrasos": "#fcd34d",
            "Malo — deudas impagas": "#f87171",
            "Sin historial": "#888"
        }
        ant_color_map = {
            "Más de 5 años": "#6ee7a0",
            "Entre 2 y 5 años": "#7dd3f8",
            "Entre 6 meses y 2 años": "#fcd34d",
            "Menos de 6 meses / Desempleado": "#f87171"
        }
        emp_color_map = {
            "Relación de dependencia": "#6ee7a0",
            "Autónomo / Freelance": "#7dd3f8",
            "Negocio propio": "#7dd3f8",
            "Trabajo informal": "#f87171"
        }

        hist_color = hist_color_map.get(historial, "#888")
        ant_color = ant_color_map.get(antiguedad, "#888")
        emp_color = emp_color_map.get(empleo, "#888")

        st.progress(pct / 100)

        st.markdown(f"""
        <div class="score-card">
            <div style="display:flex; align-items:flex-start; justify-content:space-between;">
                <div>
                    <div class="score-number" style="color:{color_nivel};">{score}</div>
                    <div class="score-label">SCORE CREDITICIO · RANGO 300 – 850</div>
                </div>
                <div class="badge" style="background:{bg_nivel}; color:{color_nivel};">{nivel}</div>
            </div>
            <div class="factor-grid">
                <div class="factor-box">
                    <div class="factor-name">Ratio deuda / ingreso</div>
                    <div class="factor-value">
                        <span class="dot" style="background:{ratio_color};"></span>
                        {round(ratio * 100)}% — {ratio_label}
                    </div>
                </div>
                <div class="factor-box">
                    <div class="factor-name">Historial crediticio</div>
                    <div class="factor-value">
                        <span class="dot" style="background:{hist_color};"></span>
                        {historial.split("—")[0].strip()}
                    </div>
                </div>
                <div class="factor-box">
                    <div class="factor-name">Antigüedad laboral</div>
                    <div class="factor-value">
                        <span class="dot" style="background:{ant_color};"></span>
                        {antiguedad}
                    </div>
                </div>
                <div class="factor-box">
                    <div class="factor-name">Tipo de empleo</div>
                    <div class="factor-value">
                        <span class="dot" style="background:{emp_color};"></span>
                        {empleo}
                    </div>
                </div>
            </div>
            <div class="rec-text">{recomendacion}</div>
        </div>
        """, unsafe_allow_html=True)
