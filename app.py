import streamlit as st
with st.form("form(1)"):
    st.markdown('''<h1 style='text-align:center;'>BMI CALCULATOR</h1>''',unsafe_allow_html=True)

    age=st.slider("Age",1,100,24)
    weight=st.slider("Weight(kg)",20,200,44)
    height_cm=st.slider("Height(cm)",100,200,150)
    height=height_cm/100
    submit= st.form_submit_button("Calculate BMI")
    if submit:
        bmi=weight/(height**2)
        st.write(f"Your BMI is:{bmi:.2f}")
        if bmi<18.5:
            st.info("Underweight")
        elif bmi>=18.5 and bmi<24.9:
            st.success("Normal weight")
        elif bmi>=25 and  bmi<29.9:
            st.warning("Over weight")
        else:
            st.error("Obese")

