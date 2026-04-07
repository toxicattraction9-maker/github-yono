from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.sessions.models import Session
from .models import App, SiteSettings

def home(request):
    apps = App.objects.all()
    site_settings = SiteSettings.objects.first()
    return render(request, 'index.html', {'apps': apps, 'site_settings': site_settings})

def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if username == 'kunal99' and password == 'kunal@3211':
            request.session['admin_logged_in'] = True
            return redirect('admin_dashboard')
        else:
            return render(request, 'admin/login.html', {'error': 'Invalid credentials'})
    return render(request, 'admin/login.html')

def admin_dashboard(request):
    if not request.session.get('admin_logged_in'):
        return redirect('admin_login')
    apps = App.objects.all().order_by('-created_at')
    edit_app = None
    if 'edit' in request.GET:
        edit_app = get_object_or_404(App, id=request.GET['edit'])
    if request.method == 'POST':
        app_id = request.POST.get('app_id')
        name = request.POST.get('name')
        icon = request.POST.get('icon')
        download_link = request.POST.get('download_link')
        bonus = request.POST.get('bonus')
        withdraw = request.POST.get('withdraw')
        category = request.POST.get('category')
        if app_id:
            app = get_object_or_404(App, id=app_id)
            app.name = name
            if icon:
                app.icon = icon
            app.download_link = download_link
            app.bonus = bonus
            app.withdraw = withdraw
            app.category = category
            app.save()
            messages.success(request, 'App updated successfully!')
        else:
            App.objects.create(
                name=name,
                icon=icon,
                download_link=download_link,
                bonus=bonus,
                withdraw=withdraw,
                category=category
            )
            messages.success(request, 'App added successfully!')
        return redirect('admin_dashboard')
    return render(request, 'admin/dashboard.html', {'apps': apps, 'edit_app': edit_app})



def admin_delete(request, app_id):
    if not request.session.get('admin_logged_in'):
        return redirect('admin_login')
    app = get_object_or_404(App, id=app_id)
    app.delete()
    messages.success(request, 'App deleted successfully!')
    return redirect('admin_dashboard')

def admin_logout(request):
    request.session.flush()
    return redirect('admin_login')

def disclaimer(request):
    return render(request, 'disclaimer.html')