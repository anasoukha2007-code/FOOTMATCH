from django.conf import settings
from django.db import models
from django.core.exceptions import ValidationError

class FootballField(models.Model):
    name = models.CharField("Nom du terrain", max_length=120)
    city = models.CharField("Ville", max_length=100)
    address = models.CharField("Adresse", max_length=255)
    description = models.TextField("Description", blank=True)
    price_per_hour = models.DecimalField("Prix par heure (DH)", max_digits=8, decimal_places=2)
    is_active = models.BooleanField("Actif", default=True)

    class Meta:
        ordering = ["city", "name"]
        verbose_name = "Terrain"
        verbose_name_plural = "Terrains"

    def __str__(self):
        return f"{self.name} — {self.city}"

class TimeSlot(models.Model):
    field = models.ForeignKey(FootballField, on_delete=models.CASCADE, related_name="slots", verbose_name="Terrain")
    date = models.DateField("Date")
    start_time = models.TimeField("Heure de début")
    end_time = models.TimeField("Heure de fin")
    is_available = models.BooleanField("Disponible", default=True)

    class Meta:
        ordering = ["date", "start_time"]
        verbose_name = "Créneau"
        verbose_name_plural = "Créneaux"
        constraints = [
            models.UniqueConstraint(fields=["field", "date", "start_time", "end_time"], name="unique_field_slot")
        ]

    def __str__(self):
        return f"{self.field} | {self.date} | {self.start_time}-{self.end_time}"

    def clean(self):
        if self.end_time <= self.start_time:
            raise ValidationError("L'heure de fin doit être après l'heure de début.")

class Reservation(models.Model):
    STATUS_CHOICES = [
        ("pending", "En attente"),
        ("confirmed", "Confirmée"),
        ("cancelled", "Annulée"),
    ]
    player = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reservations", verbose_name="Joueur")
    slot = models.OneToOneField(TimeSlot, on_delete=models.PROTECT, related_name="reservation", verbose_name="Créneau")
    created_at = models.DateTimeField("Date de création", auto_now_add=True)
    status = models.CharField("Statut", max_length=12, choices=STATUS_CHOICES, default="pending")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Réservation"
        verbose_name_plural = "Réservations"

    def __str__(self):
        return f"{self.player.username} — {self.slot} ({self.get_status_display()})"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.slot.is_available = self.status == "cancelled"
        self.slot.save(update_fields=["is_available"])
