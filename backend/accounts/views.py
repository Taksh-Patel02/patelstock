from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def login_view(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        data = json.loads(request.body)
    except:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    username = data.get('username', '').strip()
    password = data.get('password', '')
    if not username or not password:
        return JsonResponse({'error': 'Username and password required'}, status=400)
    user = authenticate(request, username=username, password=password)
    if user:
        login(request, user)
        return JsonResponse({'status': 'success', 'user': {'id': user.id, 'username': user.username, 'email': user.email}})
    return JsonResponse({'error': 'Invalid credentials'}, status=400)

@csrf_exempt
def signup_view(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        data = json.loads(request.body)
    except:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    username = data.get('username', '').strip()
    password = data.get('password', '')
    email = data.get('email', '').strip()
    if not username or not password:
        return JsonResponse({'error': 'Username and password required'}, status=400)
    if len(password) < 6:
        return JsonResponse({'error': 'Password must be at least 6 characters'}, status=400)
    if User.objects.filter(username=username).exists():
        return JsonResponse({'error': 'Username already taken'}, status=400)
    User.objects.create_user(username=username, password=password, email=email)
    return JsonResponse({'status': 'success', 'message': 'Account created! Please log in.'})

@csrf_exempt
def logout_view(request):
    logout(request)
    return JsonResponse({'status': 'success'})

from django.views.decorators.csrf import csrf_exempt, ensure_csrf_cookie

@ensure_csrf_cookie
def me_view(request):
    if request.user.is_authenticated:
        return JsonResponse({'authenticated': True, 'user': {'id': request.user.id, 'username': request.user.username}})
    return JsonResponse({'authenticated': False}, status=401)
