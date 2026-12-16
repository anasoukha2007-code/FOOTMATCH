from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import PlayerSignUpForm, SearchForm
from .models import FootballField, TimeSlot, Reservation

def home(request):
    form = SearchForm(request.GET or None)
    fields = FootballField.objects.filter(is_active=True)
    if form.is_valid() and form.cleaned_data.get("city"):
        fields = fields.filter(city__icontains=form.cleaned_data["city"])
    return render(request, "booking/home.html", {"fields": fields, "form": form})

def field_detail(request, field_id):
    field = get_object_or_404(FootballField, pk=field_id, is_active=True)
    slots = field.slots.filter(is_available=True, date__gte=timezone.localdate())
    return render(request, "booking/field_detail.html", {"field": field, "slots": slots})

def signup(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        form = PlayerSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Votre compte joueur a été créé.")
            return redirect("home")
    else:
        form = PlayerSignUpForm()
    return render(request, "registration/signup.html", {"form": form})

@login_required
def reserve_slot(request, slot_id):
    if request.method != "POST":
        return redirect("home")
    with transaction.atomic():
        slot = get_object_or_404(TimeSlot.objects.select_for_update(), pk=slot_id)
        if not slot.is_available or slot.date < timezone.localdate():
            messages.error(request, "Ce créneau n'est plus disponible.")
            return redirect("field_detail", field_id=slot.field_id)
        try:
            Reservation.objects.create(player=request.user, slot=slot)
            messages.success(request, "Votre demande de réservation a été envoyée.")
        except IntegrityError:
            messages.error(request, "Ce créneau vient d'être réservé.")
    return redirect("my_reservations")

@login_required
def my_reservations(request):
    reservations = Reservation.objects.filter(player=request.user).select_related("slot__field")
    return render(request, "booking/my_reservations.html", {"reservations": reservations})

@login_required
def cancel_reservation(request, reservation_id):
    if request.method != "POST":
        return redirect("my_reservations")
    reservation = get_object_or_404(Reservation, pk=reservation_id, player=request.user)
    if reservation.status != "cancelled":
        reservation.status = "cancelled"
        reservation.save()
        messages.success(request, "Réservation annulée.")
    return redirect("my_reservations")
