from django.urls import path
from . import views

urlpatterns = [
    path("", views.ourstory_view, name="ourstory"),
    path("activities/", views.activities_view, name="activities"),
    path("partytime/", views.partytime_view, name="partytime"),
    path("gallery/", views.gallery_view, name="gallery"),
    path("advisor/", views.advisor_view, name="advisor"),
    path("donate/", views.donate_view, name="donate"),
    path("contact/", views.contact_view, name="contact"),
]
