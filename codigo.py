
import streamlit as st

st.set_page_config(page_title="Examen sobre Tanques Modernos", page_icon="🛡️")

preguntas = [
    {
        "texto": "¿Cuál es el tanque principal de batalla actual de Estados Unidos?",
        "opciones": ["Leopard 2", "M1 Abrams", "Challenger 2", "Leclerc"],
        "correcta": "M1 Abrams"
    },
    {
        "texto": "¿Qué país fabrica el tanque Leopard 2?",
        "opciones": ["Francia", "Alemania", "Reino Unido", "Estados Unidos"],
        "correcta": "Alemania"
    },
    {
        "texto": "¿Qué tanque moderno es desarrollado por Rusia?",
        "opciones": ["T-14 Armata", "Merkava Mk4", "K2 Black Panther", "Leclerc"],
        "correcta": "T-14 Armata"
    },
    {
        "texto": "¿Qué tanque es el principal de batalla del Reino Unido?",
        "opciones": ["Challenger 2", "Leopard 2", "Abrams", "Ariete"],
        "correcta": "Challenger 2"
    },
    {
        "texto": "¿Qué tanque utiliza Israel como su principal MBT?",
        "opciones": ["Leclerc", "Merkava Mk4", "K2 Black Panther", "Type 99"],
        "correcta": "Merkava Mk4"
    },
    {
        "texto": "¿Qué tanque surcoreano es considerado uno de los más avanzados?",
        "opciones": ["Type 10", "K2 Black Panther", "Altay", "T-90"],
        "correcta": "K2 Black Panther"
    },
    {
        "texto": "¿Qué tanque francés está actualmente en servicio?",
        "opciones": ["Leclerc", "Challenger 3", "Abrams SEP v3", "Panther KF51"],
        "correcta": "Leclerc"
    },
    {
        "texto": "¿Qué tanque chino es uno de los más modernos?",
        "opciones": ["Type 99", "T-14", "Ariete", "Leopard 1"],
        "correcta": "Type 99"
    },
    {
        "texto": "¿Qué significa MBT en el contexto militar?",
        "opciones": ["Modern Battle Technology", "Main Battle Tank", "Mobile Base Tank", "Military Battle Transport"],
        "correcta": "Main Battle Tank"
    }
]

tab1, tab2 = st.tabs(["📝 Examen", "📊 Informe"])

with tab1:

    st.title("Examen Interactivo sobre Tanques Modernos")
    st.write("Las respuestas incorrectas restan 0.25 puntos.")

    with st.form("quiz_form"):

        respuestas_usuario = []

        for i, pregunta in enumerate(preguntas):
            st.subheader(f"Pregunta {i+1}")
            st.write(pregunta["texto"])
            eleccion = st.radio(
                "Elige una opción:",
                pregunta["opciones"],
                key=i
            )
            respuestas_usuario.append(eleccion)
            st.write("---")

        boton_enviar = st.form_submit_button("Entregar Examen")

    if boton_enviar:

        aciertos = 0
        errores = 0
        total = len(preguntas)

        for i in range(total):
            if respuestas_usuario[i] == preguntas[i]["correcta"]:
                aciertos += 1
            else:
                errores += 1

        nota_bruta = aciertos - (errores * 0.25)
        nota = (nota_bruta / total) * 10

        if nota < 0:
            nota = 0

        nota = round(nota, 2)

        st.divider()
        st.header(f"🎯 Resultado final: {nota} / 10")
        st.progress(nota / 10)

        # Guardamos resultados
        st.session_state["respuestas"] = respuestas_usuario
        st.session_state["nota"] = nota
        st.session_state["aciertos"] = aciertos
        st.session_state["errores"] = errores
        st.session_state["preguntas"] = preguntas


with tab2:

    st.title("📊 Informe Detallado")

    if "nota" in st.session_state:

        st.subheader(f"Nota final: {st.session_state['nota']} / 10")
        st.write(f"Aciertos: {st.session_state['aciertos']}")
        st.write(f"Errores: {st.session_state['errores']}")
        st.divider()

        for i, pregunta in enumerate(st.session_state["preguntas"]):

            respuesta_usuario = st.session_state["respuestas"][i]
            respuesta_correcta = pregunta["correcta"]

            st.write(f"**Pregunta {i+1}:** {pregunta['texto']}")

            if respuesta_usuario == respuesta_correcta:
                st.success(f"✅ Correcta: {respuesta_usuario}")
            else:
                st.error(f"❌ Incorrecta")
                st.write(f"Tu respuesta: {respuesta_usuario}")
                st.write(f"Respuesta correcta: {respuesta_correcta}")

            st.write("---")

    else:
        st.info("Primero debes completar el examen en la pestaña 📝 Examen."
