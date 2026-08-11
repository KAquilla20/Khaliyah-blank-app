import streamlit as st

st.title("Laser Routing Slip Calculator")

option = st.selectbox(
    "Choose CPT code:" 
    ,("66821","67031","67105","67110","67145","67210","67228"),
    index=None,
    placeholder="Select a procedure code. "
)

choice = option

if option == "66821":
    option2 = st.selectbox(
        "What insurance does the patient have?",
        ("MCR Allowable", "Commerical"),
        index=None,
        placeholder="Select Modifier."
    )

    choice2 = option2
    
    if option2 == "MCR Allowable":
        choice21 = "332.21"

    else:
        choice21 = "431.87"

    z = float(choice21)
    d = st.number_input("Enter Deductible Amount: ")
    c = st.number_input("Enter Coinsurance Amount: ")

    equation = d + ((z-d)*(c/100))

    equation2 = z + 0

    if st.button("Calculate Price"):
       if d >= z:
           result = equation2
           st.success(f"Result: {equation2}")
       else: z > d
       result2 = equation
       st.success(f"Result: {equation}") 

elif option == "67031":
    option2 = st.selectbox(
        "What insurance does the patient have?",
        ("MCR Allowable", "Commerical"),
        index=None
        placeholder = "Select Modifier."
    )

    choice3 = option2 

    if option2 == "MCR Allowable":
        choice31 = "385.47"
    
    else:
        choice31 = "431.87"

    z = float(choice31)
    d = st.number_input("Enter Deductible Amount: ")
    c = st.number_input("Enter Coinsurance Amount: ")

    equation = d + ((z-d)*(c/100))

    equation2 = z + 0

    if st.button("Calculate Price"):
        if d >= z:
            result = equation2
            st.success(f"Result: {equation2}")
        else: z > d
        result2 = equation
        st.success(f"Result: {equation}")

elif option == "67105":
    option2 = st.selectbox(
        "What insurance does the patient have?",
        ("MCR Allowable", "Commerical"),
        index=None,
        placeholder = "Select Modifier."
    )

    choice4 = option2

    if option2 == "MCR Allowable":
        choice41 = "599.17"
    else:
        choice41 = "778.92"

    z = float(choice41)
    d = st.number_input("Enter Deductible Amount: ")
    c = st.number_input("Enter Cosinsurance Amount: ")

    equation = d + ((z-d)*(c/100))

    equation2 = z + 0

    if st.button("Calculate Price"):
        if d >= z:
            result = equation2
            st.success(f"Result: {equation2}")
        else: z > d
        result2 = equation
        st.success(f"Result: {equation}")

elif option == "67110":
    
