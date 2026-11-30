from django.shortcuts import render

def login_user(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username == "ramit" and password == "1234":
            return render(request, "user/login.html", {
                "message": "Login successful!"
            })

        else:
            return render(request, "user/login.html", {
                "message": "Invalid username or password!"
            })

    return render(request, "user/login.html")