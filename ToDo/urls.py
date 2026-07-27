"""
URL configuration for ToDo project.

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
from home.views import home_page,todo,goal,delete_goal,delete_task,login_page,register_page,logout_func

urlpatterns = [
    path('',home_page),
    path('register/',register_page),
    path('login/',login_page),
    path('todo/',todo),
    path('goal/',goal),
    path('delete_goal/<id>',delete_goal),
    path('delete_task/<id>',delete_task),
    path('logout/',logout_func),
    path('admin/', admin.site.urls),
]
