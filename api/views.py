from django.http import JsonResponse

# Create your views here.
def home(__request__):
    return JsonResponse({
        "message": "Hello World from Django API (Cors)"
    }, status=200)