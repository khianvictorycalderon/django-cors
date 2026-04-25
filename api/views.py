from django.shortcuts import JsonResponse

# Create your views here.
def home(__request__):
    return JsonResponse({
        "message": "Hello World from API (Cors)"
    }, status=200)