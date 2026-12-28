from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render

from .forms import ComplaintForm
from .ml import find_duplicate, predict_category, predict_urgency
from .models import Complaint


@login_required
def home(request):
    form = ComplaintForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        complaint = form.save(commit=False)
        complaint.student = request.user
        text = f"{complaint.title} {complaint.description}"
        complaint.category = predict_category(text)
        complaint.urgency = predict_urgency(text)

        open_ones = Complaint.objects.filter(
            category=complaint.category, duplicate_of=None
        ).exclude(status=Complaint.Status.RESOLVED)
        complaint.duplicate_of = find_duplicate(text, open_ones)

        complaint.save()
        return redirect("home")

    complaints = Complaint.objects.filter(student=request.user).order_by("-created_at")
    return render(request, "complaints/home.html", {"form": form, "complaints": complaints})


def signup(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.save())
        return redirect("home")
    return render(request, "registration/signup.html", {"form": form})