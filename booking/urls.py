from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("terrain/<int:field_id>/", views.field_detail, name="field_detail"),
    path("inscription/", views.signup, name="signup"),
    path("connexion/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("deconnexion/", auth_views.LogoutView.as_view(), name="logout"),
    path("reservation/<int:slot_id>/", views.reserve_slot, name="reserve_slot"),
    path("mes-reservations/", views.my_reservations, name="my_reservations"),
    path("reservation/annuler/<int:reservation_id>/", views.cancel_reservation, name="cancel_reservation"),
]
