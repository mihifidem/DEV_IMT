from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from apps.trainings.models import Training, UserTraining
from apps.sessions.models import SessionBooking
from apps.shop.models import Order


@login_required
def dashboard_home(request):
    user = request.user
    trainings = Training.objects.filter(is_active=True)
    sessions = SessionBooking.objects.filter(user=user)
    orders = Order.objects.filter(user=user)
    user_trainings = UserTraining.objects.filter(user=user)

    context = {
        "trainings": trainings,
        "sessions": sessions,
        "orders": orders,
        "user_trainings": user_trainings,
    }
    return render(request, "dashboard/dashboard_home.html", context)
