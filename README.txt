********************************************   OBJECTIVE   **********************************************


    This project predicts the chances of getting accepted into Ivy League universities using machine‑learning models-Linear Regression. 
This project is built using python as the main programming language, flask is used to create the web server ,APIs and machine learning modules.
The backend is built with Flask and loads eight separate .pkl models (one for each Ivy League school).
The frontend is built with Streamlit and sends student data to the backend to receive prediction results.




*******************************THIRD PARTY MODULES USED IN THIS PROJECT*********************************** 



*****************************************BACKEND MODULES**************************************************
flask: Contains the methods to invoke the web server 
pandas:Reads the csv file 
scikit-learn:Uses the Linear Regression to calcaluate if the student will get into a ivy league or not 
joblib:Creates the .pkl file


*****************************************FRONTEND MODULES*************************************************
requests:Make POST request to backend server
streamlit:User interface




********************************FUNCTIONS USED IN THIS project*********************************************
/create_pkl: This function is used to generate the pkl files as a one time execution.
/predict:This function takes the information from the frontend and using information from the pkl files it calcaluates the answer and send it to the frontend. 


 



**************************************************VARIABLES*************************************************
Result
GPA, SAT, ACT, AP_Courses, Leadership_Positions,
Volunteer_Hours, Competitions_Won, Sports_Achievements,
Awards, Legacy, First_gen

 

 
****************************************************CREDITS*************************************************
Kaggle:data format
W3 schools:Learned mechine learning model how to use.




************************************************EXECUTION*********************************************
Step 1:Open a ternimal
Step 2:Make sure your in the frontend folder(cd frontend) 
Step 3:Activate your venv(venv\scripts\activate)
Step 4:Open a new terminal
Step 5:Make sure your in the backend folder(cd backend) 
Step 6:Activate your venv(venv\scripts\activate)
Step 7:run your backend first(python server.py)
Step 8:run your frontend seceond(streamlit run app.py)