from django.shortcuts import render
from .models import *


def home(request):
    profile = Profile.objects.first()
    projects = Project.objects.all()[:3]
    context = {
        'profile': profile,
        'projects': projects,
        'total_projects': Project.objects.count(),
        'total_skills': Skill.objects.count(),
        'total_certificates': Certificate.objects.count(),}
    return render(request, 'home.html', context)

def about(request):
    profile = Profile.objects.first()
    context = {
        'profile': profile,
        'total_projects': Project.objects.count(),
        'total_skills': Skill.objects.count(),
        'total_certificates': Certificate.objects.count(),}
    return render(request, 'about.html', context)

def projects(request):
    projects = Project.objects.all()
    context = {'projects': projects}
    return render(request, 'projects.html', context)

def skills(request):
    skills = Skill.objects.all().order_by('category', 'skillname')
    categories = Skill.objects.values_list('category',flat=True).distinct()
    context = {'skills': skills,'categories': categories,}
    return render(request, 'skills.html', context)

def certificates(request):
    certificates = Certificate.objects.all()
    context = {'certificates': certificates}
    return render(request, 'certificates.html', context)

def resume(request):
    resume = Resume.objects.first()
    context = {'resume': resume}
    return render(request, 'resume.html', context)

def contact(request):
    profile = Profile.objects.first()
    success = None
    if request.method == "POST":
        ContactMessage.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            subject=request.POST.get("subject"),
            message=request.POST.get("message"))
        success = "Your message has been sent successfully."
    context = {"profile": profile,"success": success}
    return render(request, "contact.html", context)

