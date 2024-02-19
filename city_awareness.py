#Krrish Gayash
#City awareness app
import pandas as pd
import opendatasets as od
import warnings
from tkinter import *
import pyttsx3

warnings.filterwarnings("ignore")
#Using tkinter to create app that takes input from user
root = Tk()
root.title("City Awareness")



def submit(): #When the user submits the form, this function will print the city details on the shell
    
    state = e1.get()
    city = e2.get()
    engine = pyttsx3.init() #The python "text to speech" engine will read out the details


    # Reading opensource dataset for accidents
    accidents_filename = 'US_Accidents_Dec21_Updated.csv'
    df_accidents = pd.read_csv(accidents_filename) # I use pandas module to import the data into dictionaries.
    states_by_accident = df_accidents.State.value_counts()
    cities_by_accident = df_accidents.City.value_counts()

    print(state , "accidents are" , states_by_accident[state])
    print(city , "accidents are" , cities_by_accident[city])
    
    engine.say(state + "accidents are" + str(states_by_accident[state]))
    engine.runAndWait()

    engine.say(city + "accidents are" + str(cities_by_accident[city]))
    engine.runAndWait()

    # Reading opensource dataset for COVID 19
    covid_filename = "us-counties-2022.csv"
    df_covid = pd.read_csv(covid_filename)
    df_ = df_covid[df_covid.state=="California"][df_covid.date=="2022-06-03"][df_covid.county=="Santa Clara"].cases
    print("Santa Clara Covid Cases Total in 2022 = ",df_[498126])

    engine.say("Santa Clara Covid Cases Total in 2022 = " + str(df_[498126]))
    engine.runAndWait()

    # Reading opensource dataset for Air Quality Index
    pollution_filename = "aqireport2022.csv"
    df_pollution = pd.read_csv(pollution_filename)
    df1= df_pollution[df_pollution.CBSA=="San Jose-Sunnyvale-Santa Clara, CA"]["AQI Median"]
    print("San Jose-Sunnyvale-Santa Clara AQI = ",df1[15])
    
    engine.say("San Jose-Sunnyvale-Santa Clara AQI = " + str(df1[15]))
    engine.runAndWait()

    
l1 = Label(root , text = "State: ")
l1.grid(row = 0 , column = 0)

e1 = Entry(root)
e1.grid(row = 0 , column = 1)

l2 = Label(root , text = "City: ")
l2.grid(row = 1 , column = 0)

e2 = Entry(root)
e2.grid(row = 1 , column = 1)
        
      

b1 = Button(root , text = "Submit" , fg = "spring green" , highlightbackground = "grey27" , command = submit)
b1.grid(row = 2 , column = 1)


root.mainloop()


