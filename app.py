import streamlit as st
import requests as req
st.title("Predict ivy league admission using Machine Learning 📖")
st.text("Please fill in the fields below")

result = None # Initialize result variable

row_1,row_2,row_3,row_4,= st.columns(4) # Define value input rows 
row_5,row_6,row_7,row_8= st.columns(4) 
row_9,row_10,row_11= st.columns(3) 
# Input fields
try:
    with row_1:
        GPA=st.number_input("GPA",min_value=0.0,max_value=5.0,step=0.01)
    with row_2:
        SAT=st.number_input("SAT",min_value=0,max_value=1600,step=1)
    with row_3:
        ACT=st.number_input("ACT",min_value=0,max_value=36,step=1)
    with row_4:
        AP_Courses=st.number_input("AP_Courses",min_value=0,max_value=20,step=1)
    with row_5:
        Leadership_Positions=st.number_input("Leadership_Positions",min_value=0,max_value=10,step=1)
    with row_6:
        Volunteer_Hours=st.number_input("Volunteer_Hours",min_value=0,max_value=1000,step=1)
    with row_7:
        Competitions_Won=st.number_input("Competitions_Won",min_value=0,max_value=50,step=1)
    with row_8:
        Sports_Achievements=st.number_input("Sports_Achievements",min_value=0,max_value=50,step=1)
    with row_9:    
        Awards=st.number_input("Awards",min_value=0,max_value=50,step=1)
    with row_10:
        Legacy=st.selectbox("legacy",options=["Yes","No"])    
        Legacy_num = 1 if Legacy == "Yes" else 0
    with row_11:
        First_Gen=st.selectbox("First_Gen(first person to go to college in your family)",options=["Yes","No"])
        First_gen_num = 1 if First_Gen == "Yes" else 0  
    click = st.button("Predict my college acceptance")
except Exception as e:
    st.error(f"Input Error: {e}")

# When button is clicked, collect data and make POST request
try:
    if click:
        # Ensure all fields are filled
        if (GPA is not None
        and SAT is not None
        and ACT is not None
        and AP_Courses is not None
        and Leadership_Positions is not None
        and Volunteer_Hours is not None
        and Competitions_Won is not None
        and Sports_Achievements is not None
        and Awards is not None
        and Legacy_num is not None
        and First_gen_num is not None
        ):
            #Collect data into a dictionary
            collected_data = {
                "student_data": [
                    GPA, SAT, ACT, AP_Courses, Leadership_Positions,
                    Volunteer_Hours, Competitions_Won, Sports_Achievements,
                    Awards, Legacy_num, First_gen_num
                ]
            }
            #Make POST request to backend server
            response = req.post("http://127.0.0.1:5000/predict", json=collected_data)
            if response.status_code == 200:
                result=response.json()
            else:
                st.error("Error in fetching prediction from backend.")
        else:
            st.error("Please fill in all the fields before submitting.")
except Exception as e:
    st.error(f"An error occurred: {e}")

# Display results

if result is not None:
    st.subheader("Here is your IVY League prediction from the Model🧠")
    st.subheader("🎓 Admission Predictions")

    col1, col2, col3, col4 = st.columns(4)
    with col1: st.metric("Harvard", result.get("Harvard_result", "N/A"))
    with col2: st.metric("Yale", result.get("Yale_result", "N/A"))
    with col3: st.metric("Princeton", result.get("Princeton_result", "N/A"))
    with col4: st.metric("Cornell", result.get("Cornell_result", "N/A"))
    col5, col6, col7, col8 = st.columns(4)
    with col5: st.metric("Columbia", result.get("Columbia_result", "N/A"))
    with col6: st.metric("Penn", result.get("Penn_result", "N/A"))
    with col7: st.metric("Dartmouth", result.get("Dartmouth_result", "N/A"))
    with col8: st.metric("Brown", result.get("Brown_result", "N/A"))

    
