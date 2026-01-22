import streamlit as st
import pandas as pd

if "table_data" not in st.session_state:
    st.session_state.table_data = pd.DataFrame(columns=[
        "Asignatura",
        "Código",
        "Fecha Registro",
        "Hora Inicio",
        "Hora Final",
        "Aula",
        "Maestro",
        "Campus"
    ])


def registrar_asignatura(asignatura, codigo, fecha, hora_inicio, hora_final, aula, maestro, campus):
    nueva_fila = {
        "Asignatura": asignatura,
        "Código": codigo,
        "Fecha Registro": fecha,
        "Hora Inicio": hora_inicio,
        "Hora Final": hora_final,
        "Aula": aula,
        "Maestro": maestro,
        "Campus": campus
    }

    st.session_state.table_data = pd.concat(
        [st.session_state.table_data, pd.DataFrame([nueva_fila])],
        ignore_index=True
    )

st.title("Registro de Asignaturas Matriculadas")


with st.form("formulario_asignaturas"):
    asignatura = st.text_input("Nombre de la Asignatura")
    codigo = st.text_input("Código")
    fecha = st.date_input("Fecha de Registro")
    hora_inicio = st.time_input("Hora de Inicio")
    hora_final = st.time_input("Hora Final")
    aula = st.text_input("Aula")
    maestro = st.text_input("Maestro")
    campus = st.selectbox("Campus", ["Campus Choluteca", "Campus  San Pedro Sula", "Campus Tegucigalpa"])

    btn_registrar = st.form_submit_button("Registrar Asignatura")

    if btn_registrar:
        registrar_asignatura(
            asignatura, codigo, fecha,
            hora_inicio, hora_final,
            aula, maestro, campus
        )


st.subheader("Asignaturas Registradas")
st.dataframe(st.session_state.table_data, width="stretch")

st.subheader("Filtrar por Campus")
campus_filtro = st.selectbox(
    "Selecciona un campus",
    ["Todos"] + st.session_state.table_data["Campus"].unique().tolist()
)

if campus_filtro != "Todos":
    tabla_filtrada = st.session_state.table_data[
        st.session_state.table_data["Campus"] == campus_filtro
    ]
    st.dataframe(st.session_state.table_data, width="stretch")

    




