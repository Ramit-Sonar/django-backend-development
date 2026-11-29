from django.http import HttpResponse
import pdb

def test(request):
    pdb.set_trace()
    try:
        return HttpResponse("Hello World!")

    except Exception as err:
        return HttpResponse(f"Error: {err}")