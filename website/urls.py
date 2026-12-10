from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("company/", views.company, name="company"),
    path("leadership/", views.leadership, name="leadership"),
    path("business/", views.business, name="business"),
    path("approach/", views.approach, name="approach"),
    path("contact/", views.contact, name="contact"),
    path("privacy/", views.privacy, name="privacy"),
]
