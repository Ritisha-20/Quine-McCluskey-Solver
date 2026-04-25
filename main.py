import streamlit as st
from quine_mccluskey.parser import parse_input
from quine_mccluskey.qm_core import QuineMcCluskey
from quine_mccluskey.formatter import format_expression

st.set_page_config("Quine-McCluskey Minimizer", layout="centered")

# --- App Title ---
st.title("🧮 Quine-McCluskey Boolean Minimizer")
st.markdown("Minimize Boolean expressions using the Quine-McCluskey algorithm.")

# --- Inputs ---
num_vars = st.slider("Number of Variables", 2, 6, 4)
minterms_input = st.text_input("Enter Minterms (comma-separated)", "4,8,10,11,12,15")
dontcares_input = st.text_input("Enter Don't-Cares (optional)", "9,14")
show_steps = st.checkbox("🔍 Show step-by-step simplification")

# --- Button ---
if st.button("Minimize"):
    try:
        minterms, dont_cares = parse_input(minterms_input, dontcares_input)
        qm = QuineMcCluskey(num_vars)
        essential_pis, all_pis = qm.minimize(minterms, dont_cares)

        # --- Step-by-Step Viewer ---
        if show_steps:  # Use the stored state
            st.markdown("## 🔍 Step-by-Step Simplification")

            for i, (label, data) in enumerate(qm.steps):
                with st.expander(f"Step {i+1}: {label}", expanded=False):
                    if isinstance(data, dict):
                        for key, val in sorted(data.items()):
                            st.markdown(f"**Group {key}**")
                            for item in val:
                                st.code(f"{item[0]} → covers {item[1]}")
                    elif isinstance(data, list):
                        for item in data:
                            st.code(f"{item[0]} → covers {item[1]}")
                    else:
                        st.write(data)

        # --- Output: Essential Prime Implicants ---
        st.subheader("📌 Essential Prime Implicants")
        for term, covered in essential_pis:
            st.write(f"{term} → covers {covered}")

        # --- Output: Minimized Expression ---
        st.subheader("✅ Minimized Boolean Expression")
        expression = format_expression(essential_pis, num_vars)
        st.code(expression)

    except ValueError as e:
        st.error(f"Input Error: {e}")
