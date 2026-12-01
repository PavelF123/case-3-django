from django.shortcuts import render
from .models import UserName


def index(request):
    greeting_name = None
    error_message = None

    if request.method == "POST":
        entered_name = request.POST.get("name", "").strip()

        if not entered_name:
            error_message = "Введите имя — поле не должно быть пустым."
        elif len(entered_name) > 100:
            error_message = "Имя слишком длинное (максимум 100 символов)."
        else:
            record = UserName.objects.create(name=entered_name)
            greeting_name = record.name

    context = {
        "greeting_name": greeting_name,
        "error_message": error_message,
    }
    return render(request, "greeting/index.html", context)
