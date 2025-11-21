from django.shortcuts import render
from .models import ServiceRequest, VolunteerRequest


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


# ------------------------------
# SERVICE BOOKING POST LOGIC
# ------------------------------
def serviceform(request):
    if request.method == "POST":

        # Get checked services (multiple)
        services = request.POST.getlist("service")
        service_selected = ", ".join(services)

        ServiceRequest.objects.create(
            name=request.POST.get("name"),
            age=request.POST.get("age"),
            cid=request.POST.get("cid"),
            gender=request.POST.get("gender"),
            address=request.POST.get("address"),
            phone=request.POST.get("phone"),
            email=request.POST.get("email"),

            service=service_selected,
            date=request.POST.get("date"),
            time=request.POST.get("time"),

            emergency_name=request.POST.get("emergency_name"),
            emergency_phone=request.POST.get("emergency_phone"),
        )

        return render(request, "main/thankyou.html")

    return render(request, "main/serviceform.html")


# ------------------------------
# VOLUNTEER FORM POST LOGIC
# ------------------------------
def volunteerform(request):
    if request.method == "POST":

        interests = request.POST.getlist("interests")
        interest_text = ", ".join(interests)

        # Handle optional date safely
        pub_date = request.POST.get("pub_date")
        if pub_date == "":
            pub_date = None

        VolunteerRequest.objects.create(
            name=request.POST.get("name"),
            cid=request.POST.get("cid"),
            gender=request.POST.get("gender"),
            dob=request.POST.get("dob"),

            permanent_address=request.POST.get("permanent_address"),
            present_address=request.POST.get("present_address"),

            phone=request.POST.get("phone"),
            email=request.POST.get("email"),

            case_title=request.POST.get("case_title"),
            pub_date=pub_date,       # <-- FIXED
            journal=request.POST.get("journal"),
            proof=request.POST.get("proof"),

            interests=interest_text,
            other_interest=request.POST.get("other_interest"),

            signature=request.POST.get("signature"),
            sign_date=request.POST.get("sign_date"),
        )

        return render(request, "main/thankyou.html")

    return render(request, "main/volunteerform.html")




def faq(request):
    return render(request, "main/faq.html")

def team(request):
    return render(request, "main/team.html")
