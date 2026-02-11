from django.db import models
from django.conf import settings


class Professional(models.Model):
    name = models.CharField(max_length=200)
    specialization = models.CharField(max_length=200)
    accredited = models.BooleanField(default=True)
    bio = models.TextField()
    price_individual = models.DecimalField(max_digits=8, decimal_places=2)
    price_couple = models.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        verbose_name = "Profesional"
        verbose_name_plural = "Profesionales"

    def __str__(self):
        return self.name


class SessionBooking(models.Model):

    SESSION_TYPE_CHOICES = [
        ('INDIVIDUAL', 'Consulta Individual'),
        ('PAREJA', 'Consulta Pareja'),
    ]

    STATUS_CHOICES = [
        ('PENDING', 'Pendiente'),
        ('CONFIRMED', 'Confirmada'),
        ('CANCELLED', 'Cancelada'),
    ]

    PAYMENT_STATUS_CHOICES = [
        ('UNPAID', 'No Pagado'),
        ('PAID', 'Pagado'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    professional = models.ForeignKey(Professional, on_delete=models.CASCADE)
    session_type = models.CharField(max_length=20, choices=SESSION_TYPE_CHOICES)
    scheduled_date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='UNPAID')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Reserva de Sesión"
        verbose_name_plural = "Reservas de Sesiones"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.session_type}"
