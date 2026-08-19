import streamlit as st


st.title("Laser Routing Slip Calculator")


option = st.selectbox(
    "Choose CPT code:"
    ,("66821","67031","67105","67110","67145","67210","67228" ),
    index=None,
    placeholder="Select a procedure code. "
)
choice = option


if option == "66821":
    option2 = st.selectbox(
        "What insurance does the patient have?",
        ("MCR Allowable", "Commercial"),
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
    c = st.number_input("Enter Coinsurance Percentage: ")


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
        ("MCR Allowable", "Commercial"),
        index=None,
        placeholder = "Select Modifier."
    )


    choice3 = option2


    if option2 == "MCR Allowable":
        choice31 = "385.47"
   
    else:
        choice31 = "501.11"


    z = float(choice31)
    d = st.number_input("Enter Deductible Amount: ")
    c = st.number_input("Enter Coinsurance Percentage: ")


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
        ("MCR Allowable", "Commercial"),
        index=None,
        placeholder = "Select Modifier."
    )


    choice4 = option2


    if option2 == "MCR Allowable":
        choice41 = "264.89"
    else:
        choice41 = "344.36"


    z = float(choice41)
    d = st.number_input("Enter Deductible Amount: ")
    c = st.number_input("Enter Coinsurance Percentage: ")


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
    option2 = st.selectbox(
        "What insurance does the patient have?",
        ("MCR Allowable", "Commercial"),
        index=None,
        placeholder = "Select Modifier"
    )


    choice5 = option2


    if option2 == "MCR Allowable":
        choice51 = "882.45"
    else:
        choice51 = "1147.19"


    z = float(choice51)
    d = st.number_input("Enter Deductible Amount: ")
    c = st.number_input("Enter Coinsurance Percentage: ")


    equation = d + ((z-d)*(c/100))


    equation2 = z + 0


    if st.button("Calculate Price"):
        if d >= z:
            result = equation2
            st.success(f"Result: {equation2}")
        else: z > d
        result2 = equation
        st.success(f"Result: {equation}")


elif option == "67145":
    option2 = st.selectbox(
        "What insurance does the patient have?",
        ("MCR Allowable", "Commercial"),
        index=None,
        placeholder = "Select Modifier"
    )


    choice6 = option2


    if option2 == "MCR Allowable":
        choice61 = "241.67"
    else:
        choice61 = "646.06"


    z = float(choice61)
    d = st.number_input("Enter Deductible Amount: ")
    c = st.number_input("Enter Coinsurance Percentage: ")


    equation = d + ((z-d)*(c/100))


    equation2 = z + 0


    if st.button("Calculate Price"):
        if  d >= z:
            result = equation2
            st.success(f"Result: {equation2}")
        else: z > d
        result2 = equation
        st.success(f"Result: {equation}")


elif option == "67210":
    option2 = st.selectbox(
        "What insurance does the patient have?",
        ("MCR Allowable", "Commercial"),
        index=None,
        placeholder = "Select Modifier"
    )


    choice7 = option2


    if option2 == "MCR Allowable":
        choice71 = "510.63"
    else:
        choice71 = "663.82"


    z = float(choice71)
    d = st.number_input("Enter Deductible Amount: ")
    c = st.number_input("Enter Coinsurance Percentage: ")


    equation = d + ((z-d)*(c/100))


    equation2 = z + 0


    if st.button("calculate Price"):
        if d >= z:
            result = equation2
            st.success(f"Result: {equation2}")
        else: z > d
        result2 = equation
        st.success(f"Result: {equation}")


elif option == "67228":
    option2 = st.selectbox(
        "What insurance does the patient have?",
        ("MCR Allowable", "Commercial"),
        index=None,
        placeholder = "Select Modifier"
    )


    choice8 = option2


    if option2 == "MCR Allowable":
        choice81 = "336.54"
    else:
        choice81 = "1236.84"


    z = float(choice81)
    d = st.number_input("Enter Deductible Amount: ")
    c = st.number_input("Enter Coinsurance Percentage: ")


    equation = d + ((z-d)*(c/100))


    equation2 = z + 0


    if st.button("Calculate Price"):
        if d >= z:
            result = equation2
            st.success(f"Result: {equation2}")
        else: z > d
        result2 = equation
        st.success(f"Result: {equation}")


else:
    st.write("Goodbye!")
