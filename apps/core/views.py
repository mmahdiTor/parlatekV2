from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import ContactMessageForm


def home(request):
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "درخواست شما ثبت شد. از اینکه با PARLATEK در ارتباط هستید سپاسگزاریم.")
            return redirect("home")
        messages.error(request, "لطفاً موارد مشخص‌شده را بررسی کنید.")
    else:
        form = ContactMessageForm()

    return render(request, "core/home.html", {"form": form})
