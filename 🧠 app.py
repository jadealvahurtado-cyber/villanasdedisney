import streamlit as st
import random

st.set_page_config(page_title="Trivia Villanas Disney", page_icon="👑")

st.title("👑 Trivia: Villanas de Disney")
st.write("Responde las 5 preguntas. ¡Veamos si eres un experto!")

# Base de preguntas
questions = [
    {
        "question": "¿Cómo se llama la villana de La Sirenita?",
        "options": ["Úrsula", "Maléfica", "Cruella", "Jafar"],
        "answer": "Úrsula"
    },
    {
        "question": "¿Qué villana puede transformarse en dragón?",
        "options": ["Maléfica", "Reina Grimhilde", "Madre Gothel", "Yzma"],
        "answer": "Maléfica"
    },
    {
        "question": "¿Qué villana está obsesionada con los abrigos de piel?",
        "options": ["Cruella de Vil", "Úrsula", "Lady Tremaine", "Yzma"],
        "answer": "Cruella de Vil"
    },
    {
        "question": "¿Quién es la villana de Blancanieves?",
        "options": ["Reina Grimhilde", "Maléfica", "Úrsula", "Cruella"],
        "answer": "Reina Grimhilde"
    },
    {
        "question": "¿Qué villana busca la juventud eterna en Enredados?",
        "options": ["Madre Gothel", "Maléfica", "Yzma", "Cruella"],
        "answer": "Madre Gothel"
    }
]

# Mezclar opciones en cada ejecución
shuffled_questions = []
for q in questions:
    options = q["options"].copy()
    random.shuffle(options)
    shuffled_questions.append({
        "question": q["question"],
        "options": options,
        "answer": q["answer"]
    })

# Guardar respuestas del usuario
user_answers = []

with st.form("quiz_form"):
    for i, q in enumerate(shuffled_questions):
        user_choice = st.radio(
            f"{i+1}. {q['question']}",
            q["options"],
            key=i
        )
        user_answers.append((user_choice, q["answer"]))

    submit = st.form_submit_button("Ver resultados")

if submit:
    score = sum([1 for user, correct in user_answers if user == correct])

    st.subheader(f"Tu puntaje: {score}/5")

    if score == 5:
        st.success("¡Perfecto! 🏆 Eres un maestro de las villanas Disney")

        # Animación 🎉
        st.balloons()

        st.markdown(
            """
            <div style="text-align:center; font-size:24px; color:purple;">
            ✨ ¡Dominas el lado oscuro de Disney! ✨
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.warning("¡Sigue intentando! 😈")
