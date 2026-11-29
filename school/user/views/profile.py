from django.http import HttpResponse

def profile(request):
    user_name = "Ramit"
    user_email = "ramit@gmail.com"
    user_role = "computer engineering student"

    return HttpResponse(
         f"""
        <h1>User Profile</h1>
        <h2>Name: {user_name}</h2>
        <p>Email: {user_email}</p>
        <p>Role: {user_role}</p>
        """
    )

