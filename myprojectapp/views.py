from django.shortcuts import render
from django.http import HttpResponse

import joblib
import os
import numpy as np



#using table 
from .models import UserDetails # here we use .models becouse "." indicates same folder

# Create your views here.
def home(request):
    return render(request,"home.html")

def about(request):
    return render(request,"about.html")

BASE_DIR = os.path.dirname(__file__)

MODEL_PATH = os.path.join(BASE_DIR, "logisticregression.pkl")


model = joblib.load(MODEL_PATH)



def main(request):
    if request.method=="POST":
        CGPA=float(request.POST.get("CGPA"))
        Internships=int(request.POST.get("Internships"))
        AptitubeScore=float(request.POST.get("AptitubeScore"))
        CommunicationSkills=float(request.POST.get("CommunicationSkills"))
        Project=int(request.POST.get("Project"))

        input_data = np.array([[CGPA,Internships,AptitubeScore,CommunicationSkills,Project]])
        

        prediction = model.predict(input_data)

        result = "Placed" if prediction[0] == 1 else "Not Placed"
       

       # result= "Placed" if prediction[0]==1 else "Not Placed"

    return render(request,"mainpage.html",{"result": result})


def error(request):
    return render(request,"error.html")

def register(request):
    if request.method=="POST":
        username=request.POST.get("getusername")
        email= request.POST.get("getemail")
        password=request.POST.get("getpassword")
        dateofbirth=request.POST.get("getdob")

        print(username,email,password,dateofbirth)

        # we need to stroe the details

        details=UserDetails(username=username, email=email,password=password,dob=dateofbirth) # first username from table other is from user
        details.save() # to save the details

    return render(request,"register.html")

def login(request):
    if request.method=="POST":
        username=request.POST.get("getusername")
        password=request.POST.get("getpassword")
        print(username,password)
        user=UserDetails.objects.filter(username=username,password=password).first()

        if user:
            return render(request,"mainpage.html")
        else:
            return render(request,"error.html")

    return render(request , "login.html")