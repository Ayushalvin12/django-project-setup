from django.http import JsonResponse
from django.contrib.auth.models import User

# Create your views here.

def profile_view(request):
    user = User.objects.first()

    if not user:
        return JsonResponse(
            {"error":"NO users found"},
            status=404
        )
    return JsonResponse(
        {
            "id":user.id,
            "username":user.username
        }
    )