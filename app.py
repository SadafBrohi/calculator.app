import streamlit as st

# Page config
st.set_page_config(page_title="Simple Calculator", page_icon="🧮", layout="centered")

# Title
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>🧮 Simple Calculator</h1>", unsafe_allow_html=True)
st.write("Perform quick calculations with a clean and simple interface.")

# Layout with columns
col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input("Enter first number:", value=0.0, step=1.0)

with col2:
    num2 = st.number_input("Enter second number:", value=0.0, step=1.0)

# Operation selection in center
st.markdown("### Select Operation")
operation = st.radio(
    "Choose an operation:",
    ["➕ Addition", "➖ Subtraction", "✖ Multiplication", "➗ Division"],
    horizontal=True
)

# Calculate button in center
if st.button("Calculate 🚀", use_container_width=True):
    if operation.startswith("➕"):
        result = num1 + num2
    elif operation.startswith("➖"):
        result = num1 - num2
    elif operation.startswith("✖"):
        result = num1 * num2
    elif operation.startswith("➗"):
        if num2 != 0:
            result = num1 / num2
        else:
            result = "❌ Error! Division by zero."
    else:
        result = "Invalid operation"

    # Show result in a styled box
    st.markdown(
        f"""
        <div style="padding:15px; border-radius:10px; background-color:#f0f2f6; text-align:center;">
            <h3 style="color:#333;">✅ Result: <span style="color:#4CAF50;">{result}</span></h3>
        </div>
        """,
        unsafe_allow_html=True
    )
