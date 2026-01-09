"""
URL configuration for echopact project.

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
from pages.views import home, about, services, training, clients, contact # Import the view we just created
# Import built-in auth views
from django.contrib.auth import views as auth_views
from pages import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),  # The empty '' means "the homepage"
    path('about/', about, name='about'),  # About page URL
    path('services/', services, name='services'),  # Services page URL
    path('training/', training, name='training'),  # Training page URL
    path('clients/', clients, name='clients'),  # Clients page URL
    path('contact/', contact, name='contact'),  # Contact page URL

# --- Authentication URLs ---
    # 1. Login Page (Uses Django's built-in view)
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    
    # 2. Logout Action
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # 3. Sign Up / Registration Page (Custom view we will make next)
    path('signup/', views.signup, name='signup'), 
]

