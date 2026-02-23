import streamlit as st

st.title("Simple Calculator")


num1 = st.number_input("Enter the First number")
num2 = st.number_input("Enter the Second number")

Operation = st.selectbox("choose Op", ["add", "sub","mul" , "div"] )
res = 0
if st.button("Calculate"):
    if Operation == "add":
        res = num1 + num2
    elif Operation == "sub":
        res = num1 - num2
    elif Operation == "mul":
        res = num1 * num2
    elif Operation == "div":
        if num2 != 0:
            res = num1 / num2
        else:
            st.write("not divisible by zero")
st.write(Operation , " : " , res)

