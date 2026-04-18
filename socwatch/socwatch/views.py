from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
import json
try:
    import psutil
except ImportError:
    psutil = None
from monitor.models import InputLog, ViolationLog

def home(request):
    if request.method == 'POST':
        name = request.session.get('name')
        if not name:
            return redirect('login')
        message = request.POST.get('message', '').strip()
        if message:
            InputLog.objects.create(name=name, message=message)
        return redirect('home')

    name = request.session.get('name')
    messages = []
    if name:
        messages = InputLog.objects.filter(name=name).order_by('-created_at')[:5]
    return render(request, 'index.html', {'name': name, 'messages': messages})


def monitor_view(request):
    if psutil is None:
        return render(request, 'monitor.html', {'error': 'psutil is not installed. Run ".venv\Scripts\pip install psutil".'})

    cpu_percent = psutil.cpu_percent(interval=0.5)
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    return render(request, 'monitor.html', {
        'cpu_percent': cpu_percent,
        'memory_total': round(mem.total / 1024**3, 2),
        'memory_used': round(mem.used / 1024**3, 2),
        'memory_percent': mem.percent,
        'disk_total': round(disk.total / 1024**3, 2),
        'disk_used': round(disk.used / 1024**3, 2),
        'disk_percent': disk.percent,
    })


def login_view(request):
    if request.method == 'POST':
        name = request.POST.get('name', 'User').strip() or 'User'
        request.session['name'] = name
        return redirect('home')
    return render(request, 'login.html')


def logout_view(request):
    request.session.pop('name', None)
    return redirect('home')

def log_dashboard(request):
    name = request.session.get('name')
    if not name:
        return redirect('login')
    logs = InputLog.objects.filter(name=name).order_by('-created_at')[:20]
    violations = ViolationLog.objects.filter(name=name).order_by('-created_at')[:20]
    return render(request, 'logs.html', {'logs': logs, 'violations': violations, 'name': name})


def logs_json(request):
    name = request.session.get('name')
    if not name:
        return JsonResponse({'error': 'login required'}, status=401)
    logs = InputLog.objects.filter(name=name).order_by('-created_at')[:50]
    data = [
        {
            'id': log.id,
            'name': log.name,
            'message': log.message,
            'created_at': log.created_at.isoformat(),
        }
        for log in logs
    ]
    return JsonResponse({'logs': data})

def about(request):
    return render(request, 'about.html')

def contact(request):
    return HttpResponse("This is the contact page of socwatch")

def exam_view(request):
    name = request.session.get('name')
    if not name:
        return redirect('login')
    return render(request, 'exam.html', {'name': name})

@csrf_exempt
def log_violation(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            name = request.session.get('name', 'Anonymous')
            violation_type = data.get('type')
            details = data.get('details', '')
            
            ViolationLog.objects.create(
                name=name,
                violation_type=violation_type,
                details=details
            )
            return JsonResponse({'status': 'success'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'ignored'}, status=405)
