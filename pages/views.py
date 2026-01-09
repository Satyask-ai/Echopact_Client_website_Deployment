from django.shortcuts import render, redirect
import datetime
# Import the form for creating new users
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def home(request):
    # This dictionary holds all the data we want to send to the template
    context = {
        "company_name": "EchoPact",
        "current_year": datetime.datetime.now().year,
        "services": [
            "Cloud Architecture",
            "AI Implementation",
            "Cybersecurity",
            "Python Development"
        ]
    }
    return render(request, 'home.html', context)

def about(request):
    context = {
        "company_name": "EchoPact",
        "team_count": 10,
        "location": "Chicago, IL"
    }
    return render(request, 'about.html', context)

def services(request):
    # 1. Define the data you want to show
    my_services = [
        "Cloud Architecture", 
        "AI Implementation", 
        "Cybersecurity", 
        "Python Development"
    ]
    
    # 2. Pack it into a context dictionary
    context = {
        "services": my_services
    }
    
    # 3. Pass the context to the template
    return render(request, 'services.html', context)

def training(request):
    context = {
        "company_name": "EchoPact",
      
        "enrollment_contact": "enroll@echopact.com"
    }
    return render(request, 'traning.html', context)

def clients(request):
    context = {
        "company_name": "EchoPact",
        "client_list": [
            "TechCorp",
            "InnovateX",
            "SecureIT",
            "DataSolutions"
        ],
        "testimonials": [
            {"client": "TechCorp", "feedback": "Excellent service and support!"},
            {"client": "InnovateX", "feedback": "Highly recommend EchoPact for AI solutions."}
        ]
    }
    return render(request, 'clients.html', context)

def contact(request):
    context = {
        "company_name": "EchoPact",
        "contact_email": "contact@echopact.com",
        "contact_phone": "+1-800-555-1234",
        "office_address": "123 Echo St, Chicago, IL"
    }
    return render(request, 'contact.html', context)

def signup(request):
    """Handles new user registration"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Log the user in immediately after signing up
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    
    return render(request, 'signup.html', {'form': form})