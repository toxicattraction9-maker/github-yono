"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from apps.views import home, admin_login, admin_dashboard, admin_delete, admin_logout, disclaimer

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('disclaimer/', disclaimer, name='disclaimer'),
    path('admin-login/', admin_login, name='admin_login'),
    path('admin-panel/', admin_dashboard, name='admin_dashboard'),
    path('admin-panel/delete/<int:app_id>/', admin_delete, name='admin_delete'),
    path('admin-panel/logout/', admin_logout, name='admin_logout'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
