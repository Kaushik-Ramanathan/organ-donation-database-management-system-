from django.shortcuts import render, redirect
from .models import Donor, Recipient

def home(request):
    return render(request, 'core/home.html')

def register_donor(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        blood_group = request.POST.get('blood_group')
        organ = request.POST.get('organ')
        Donor.objects.create(name=name, age=age, blood_group=blood_group, organ=organ)
        return redirect('home')
    return render(request, 'core/donor_registration.html')

def register_recipient(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        blood_group = request.POST.get('blood_group')
        organ = request.POST.get('organ')
        Recipient.objects.create(name=name, age=age, blood_group=blood_group, organ=organ)
        return redirect('home')
    return render(request, 'core/recipient_registration.html')

def admin_dashboard(request):
    donors = Donor.objects.all()
    recipients = Recipient.objects.all()
    matches = []

    for donor in donors:
        for recipient in recipients:
            if donor.blood_group == recipient.blood_group and donor.organ == recipient.organ:
                matches.append({'donor': donor, 'recipient': recipient})

    return render(request, 'core/admin_dashboard.html', {
        'donors': donors,
        'recipients': recipients,
        'matches': matches
    })
