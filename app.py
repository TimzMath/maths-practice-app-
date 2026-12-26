import random
import streamlit as st

st.title("Multi-Level Math Practice Engine")

level = st.selectbox(
    "Select Your Level:",
    ["Junior Secondary (Grade 7-9)", "Senior Secondary (KCSE)", "University"]
)

if st.button("Generate New Problem"):
    if level == "Junior Secondary (Grade 7-9)":
        a = random.randint(2, 9)
        x = random.randint(1, 12)
        b = random.randint(1, 20)
        c = a * x + b
        st.write(f"**Solve for x:**  {a}x + {b} = {c}")
        with st.expander("Show Worked Steps"):
            st.write(f"1. Subtract {b} from both sides: {a}x = {c - b}")
            st.write(f"2. Divide by {a}: **x = {x}**")

    elif level == "Senior Secondary (KCSE)":
        r1 = random.randint(-6, 6)
        r2 = random.randint(-6, 6)
        b = -(r1 + r2)
        c = r1 * r2
        st.write(f"**Solve the quadratic equation:**  x² + ({b})x + ({c}) = 0")
        with st.expander("Show Marking-Scheme Steps"):
            st.write(f"1. Find two numbers that multiply to {c} and add to {b}: {-r1} and {-r2}")
            st.write(f"2. Factorize: (x - {r1})(x - {r2}) = 0")
            st.write(f"3. Roots: **x = {r1} or x = {r2}**")

    else:
        n = random.randint(2, 5)
        coeff = random.randint(2, 8)
        st.write(f"**Differentiate with respect to x:**  y = {coeff}x^{n}")
        with st.expander("Show Worked Steps"):
            st.write(f"1. Apply the power rule d/dx(axⁿ) = n·axⁿ⁻¹")
            st.write(f"2. dy/dx = {n} · {coeff}x^{n-1} = **{n * coeff}x^{n - 1}**")
