
from django.shortcuts import render, redirect
from django.contrib.auth.models import User

def login_user(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        # Check if username already exists
        if User.objects.filter(username=username).exists():

            return redirect("/user/login/?message=Username+already+exists!")

        else:

            # Store user in database
            User.objects.create_user(
                username=username,
                password=password
            )

            return redirect("/user/login/?message=Registration+successful!")

    message = request.GET.get("message")

    return render(request, "user/login.html", {
        "message": message
    })



# from django.shortcuts import render, redirect
# from django.contrib.auth.models import User

# def login_user(request):

#     if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")

#         # Print submitted data in terminal
#         print("Username:", username)
#         print("Password:", password)

#         if username == "ramit" and password == "1234":
#             return redirect("/user/login/?message=Login+successful!")
#         else:
#             return redirect("/user/login/?message=Invalid+username+or+password!")
#         User.objects.create_user(username=username, password=password)

#     message = request.GET.get("message")

#     return render(request, "user/login.html", {
#         "message": message
#     }) 
