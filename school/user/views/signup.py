
from django.shortcuts import render, redirect
from django.contrib.auth.models import User

def register_user(request):

    if request.method == "POST":

        # Get form data
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # Check password matching
        if password != confirm_password:
            return render(request, "user/signup.html", {
                "message": "Passwords do not match!"
            })

        # Check existing username
        if User.objects.filter(username=username).exists():
            return render(request, "user/signup.html", {
                "message": "Username already exists!"
            })

        # Check existing email
        if User.objects.filter(email=email).exists():
            return render(request, "user/signup.html", {
                "message": "Email already registered!"
            })

        # Save user in database
        User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            email=email,
            username=username,
            password=password
        )

        return render(request, "user/signup.html", {
            "message": "Registration successful!"
        })

    return render(request, "user/signup.html")
