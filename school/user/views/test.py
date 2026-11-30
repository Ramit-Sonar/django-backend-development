from django.shortcuts import render
from django.http import HttpResponse

def test(request):
    try:
        return render(request, "user/test.html")

    except Exception as err:
        return HttpResponse(f"Error: {err}")