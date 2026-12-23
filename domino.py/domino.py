import random
import streamlit as st

st.title("Adivina el número")

if "secreto" not in st.session_state:
    st.session_state.secreto = random.randint(1, 50)
    st.session_state.intentos = []
    st.session_state.vidas = 7
    st.session_state.terminado = False

if not st.session_state.terminado:
    ok = st.number_input("adivina el numero", min_value=1, max_value=50, step=1)
    if st.button("Probar número"):
        st.session_state.intentos.append(ok)
        if ok == st.session_state.secreto:
            st.success(f"muy bien ganaste en : {len(st.session_state.intentos)} intentos")
            st.session_state.terminado = True
        else:
            st.session_state.vidas = st.session_state.vidas - 1
            if st.session_state.vidas > 0:
                st.warning(f"vuelve a intentarlo (te quedan {st.session_state.vidas} vidas)")
                st.session_state.secreto = random.randint(1, 50)
            else:
                st.error("perdiste")
                st.session_state.terminado = True

if st.session_state.terminado:
    if st.button("Jugar de nuevo"):
        del st.session_state["secreto"]
        st.rerun()