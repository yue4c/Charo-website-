from django.shortcuts import render

def index(request):
    return render(request, "main/index.html")

def aboutus(request):
    return render(request, "main/aboutus.html")

def awareness(request):
    return render(request, "main/awareness.html")

def services(request):
    return render(request, "main/services.html")

def healthcheckup(request):
    return render(request, "main/healthcheckup.html")

def healtheducation(request):
    return render(request, "main/healtheducationsession.html")

def mentalhealth(request):
    return render(request, "main/mentalhealthcounselling.html")

def communityoutreach(request):
    return render(request, "main/communityoutreach.html")

def casestudy(request):
    return render(request, "main/casestudy.html")

def casestudy1(request):
    return render(request, "main/casestudy1.html")

def casestudy2(request):
    return render(request, "main/casestudy2.html")

def casestudy3(request):
    return render(request, "main/casestudy3.html")

def serviceform(request):
    return render(request, "main/serviceform.html")

def volunteerform(request):
    return render(request, "main/volunteerform.html")

def faq(request):
    return render(request, "main/faq.html")

def team(request):
    return render(request, "main/team.html")
