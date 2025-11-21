from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("aboutus/", views.aboutus, name="aboutus"),
    path("awareness/", views.awareness, name="awareness"),
    path("services/", views.services, name="services"),

    path("healthcheckup/", views.healthcheckup, name="healthcheckup"),
    path("healtheducation/", views.healtheducation, name="healtheducation"),
    path("mentalhealth/", views.mentalhealth, name="mentalhealth"),
    path("communityoutreach/", views.communityoutreach, name="communityoutreach"),

    path("casestudy/", views.casestudy, name="casestudy"),
    path("casestudy1/", views.casestudy1, name="casestudy1"),
    path("casestudy2/", views.casestudy2, name="casestudy2"),
    path("casestudy3/", views.casestudy3, name="casestudy3"),

    path("serviceform/", views.serviceform, name="serviceform"),
    path("volunteerform/", views.volunteerform, name="volunteerform"),

    path("faq/", views.faq, name="faq"),
    path("team/", views.team, name="team"),
]
