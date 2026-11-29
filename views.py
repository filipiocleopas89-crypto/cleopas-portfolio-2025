from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import ContactForm
from .models import Profile, Education, Skill, Project, Experience

def home(request):
    profile = Profile.objects.first()
    educations = Education.objects.all()
    skills = Skill.objects.all()
    projects = Project.objects.all()
    experiences = Experience.objects.all()
    form = ContactForm()

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Obrigadu! Ita-nia mensajen simu ona.")
            return redirect("home")

    context = {
        "profile": profile,
        "educations": educations,
        "skills": skills,
        "projects": projects,
        "experiences": experiences,
        "form": form,
    }
    return render(request, "portfolio/home.html", context)
