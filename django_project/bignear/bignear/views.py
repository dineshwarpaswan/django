from django.http import HttpResponse
from django.shortcuts import render


def homePage(request):
    data= {
        "title": "Home Cource",
        "bdata": "Welecome to django project and bignear my app",
        "courceList" : ["python","MSQL","PHP","JAVA","JAVASCRIPT"],
        "cources":[
            {"Name":"Dineshwar","cource_name":"ruby","cource_fee":500},
            {"Name":"Ravinder","cource_name":"C++","cource_fee":700},
            {"Name":"Alock Raj","cource_name":"JAVA","cource_fee":800},
        
            ], 
        "digits":[50,60,70,80,90,100], 
        "digit":[]
    }
    return render(request,"index.html",data)

def aboutUS(request):
    return render(request,"about.html")

def contactus(request):
    return render(request,"contactus.html")

def carrier(request):
    return HttpResponse("<h1>This is Carreir  page</h1>")


def cource(request):
    return HttpResponse("<h1>Diffrent type of cource</h1>")

def courceDetails(request,cource_id):
    return HttpResponse(cource_id)