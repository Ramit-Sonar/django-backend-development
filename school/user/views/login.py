
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

def login_user(request):

    if request.method == "POST":

        # Get form data
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Check existing user's credentials
        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            # Login existing user
            login(request, user)

            return redirect("/user/login/?message=Login+successful!")

        else:

            return redirect("/user/login/?message=Invalid+username+or+password!")

    # Get message from URL
    message = request.GET.get("message")

    return render(request, "user/login.html", {
        "message": message
    })
