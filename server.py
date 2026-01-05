from flask import Flask,jsonify,request
import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib as jb
import math
app=Flask(__name__)
model = LinearRegression()


#Code to generate pkl files
'''
@app.route("/create_pkl", methods=["POST"])
def create_pkl():
    df=pd.read_csv('data\ivy_data2.csv')
    all_features=df[['GPA','SAT','ACT','AP_Courses','Leadership_Positions','Volunteer_Hours','Competitions_Won','Sports_Achievements','Awards','Legacy','First_Gen']]

    Harvard_dep_var=df['Harvard_Prob']
    model.fit(all_features,Harvard_dep_var)
    jb.dump(model,'Harvard.pkl')
  #  return jsonify({"message":" Harvard is genetraded "})

    Yale_dep_var=df['Yale_Prob']
    model.fit(all_features,Yale_dep_var)
    jb.dump(model,'Yale.pkl')
   # return jsonify({"message":" Yale is genetraded "})

    Cornell_dep_var=df['Cornell_Prob']
    model.fit(all_features,Cornell_dep_var)
    jb.dump(model,'Cornell.pkl')
   # return jsonify({"message":" Cornell is genetraded "})

    Princeton_dep_var=df['Princeton_Prob']
    model.fit(all_features,Princeton_dep_var)
    jb.dump(model,'Princeton.pkl')
   # return jsonify({"message":" Princeton is genetraded "})


    Columbia_dep_var=df['Columbia_Prob']
    model.fit(all_features,Columbia_dep_var)
    jb.dump(model,'Columbia.pkl')
   # return jsonify({"message":" Columbia is genetraded "})

    Penn_dep_var=df['Penn_Prob']
    model.fit(all_features,Penn_dep_var)
    jb.dump(model,'Penn.pkl')
   # return jsonify({"message":" Penn is genetraded "})

    Dartmouth_dep_var=df['Dartmouth_Prob']
    model.fit(all_features,Dartmouth_dep_var)
    jb.dump(model,'Dartmouth.pkl')
  #  return jsonify({"message":" Dartmouth is genetraded "})

    Brown_dep_var=df['Brown_Prob']
    model.fit(all_features,Brown_dep_var)
    jb.dump(model,'Brown.pkl')
   # return jsonify({"message":" Brown is genetraded "})

    Cornell_dep_var=df['Cornell_Prob']
    model.fit(all_features,Cornell_dep_var)
    jb.dump(model,'Cornell.pkl')
    return jsonify({"message":" 8 pkl files  genetraded "})


'''
#Prediction using the pkl files
@app.route("/predict", methods=["POST"]) 
def predict():
    try:
        Harvard_model=jb.load('Harvard.pkl')
        Yale_model=jb.load('Yale.pkl')   
        Princeton_model=jb.load('Princeton.pkl')
        Columbia_model=jb.load('Columbia.pkl')
        Penn_model=jb.load('Penn.pkl')
        Dartmouth_model=jb.load('Dartmouth.pkl')
        Brown_model=jb.load('Brown.pkl')
        Cornell_model=jb.load('Cornell.pkl')

        data=request.get_json()['student_data']


        Harvard_result=Harvard_model.predict([data])
        Yale_result=Yale_model.predict([data])
        Princeton_result=Princeton_model.predict([data])
        Columbia_result=Columbia_model.predict([data])  
        Penn_result= Penn_model.predict([data])
        Dartmouth_result=Dartmouth_model.predict([data])
        Brown_result=Brown_model.predict([data])
        Cornell_result=Cornell_model.predict([data])

        #Getting results and sending to front end  
        return jsonify({"message":" this is the result from backend ","Harvard_result":str(math.floor(Harvard_result[0]*100))+"%",
                        "Yale_result":str(math.floor(Yale_result[0]*100))+"%",
                        "Princeton_result":str(math.floor(Princeton_result[0]*100))+"%",
                        "Columbia_result":str(math.floor(Columbia_result[0]*100))+"%",
                        "Penn_result":str(math.floor(Penn_result[0]*100))+"%",  
                        "Dartmouth_result":str(math.floor(Dartmouth_result[0]*100))+"%",
                        "Brown_result":str(math.floor(Brown_result[0]*100))+"%",
                    "Cornell_result":str(math.floor(Cornell_result[0]*100))+"%"
                        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500
                       
app.run(debug=True)