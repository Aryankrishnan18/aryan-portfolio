from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Profile, AcademicItem, ResearchItem, SkillCategory, ProjectItem

ALLOWED_ADMIN_EMAILS = {
    "ak24ms070@iiserkol.ac.in",
    "imaryankrishnan@gmail.com",
}


def is_authorized_owner(user):
    return user.is_authenticated and user.email.lower() in ALLOWED_ADMIN_EMAILS


def seed_initial_data():
    profile = Profile.objects.first()
    if not profile or not profile.name:
        Profile.objects.all().delete()
        profile = Profile.objects.create(
            welcome_tag="Welcome to My Personal Website",
            name="Aryan Krishnan",
            location="Darbhanga, Bihar, India",
            age=20,
            institutional_email="ak24ms070@iiserkol.ac.in",
            personal_email="imaryankrishnan@gmail.com",
            youtube_channel="ScienSER",
            role_prefix="Chemistry Major pursuing an integrated BS–MS dual degree at the",
            institution_highlight="Indian Institute of Science Education and Research (IISER) Kolkata",
            bio="I am passionate about exploring the fascinating world of chemistry and its applications in various fields. My academic journey has provided me with a strong foundation in chemical principles, laboratory techniques, solid-state chemistry and catalyst design, quantum & kinetics, and research methodologies.",
            github_url="https://github.com/Aryankrishnan18",
            linkedin_url="https://www.linkedin.com/in/aryan-krishnan-2698b5355/",
        )

    if not AcademicItem.objects.exists():
        AcademicItem.objects.bulk_create([
            AcademicItem(
                institution="IISER Kolkata (Indian Institute of Science Education and Research)",
                subtitle="BS–MS Dual Degree • Mohanpur, West Bengal",
                bullets="Academic Standing: Semester 3 SGPA: 8.60 | Cumulative CGPA: 7.72",
                order=1,
            ),
            AcademicItem(
                institution="+2 Rosera High School (BSEB)",
                subtitle="Class 12 (Higher Secondary) • Rosera, Bihar",
                bullets="Result: 88% | Achievement: Secured 1st Rank in Rosera Town",
                order=2,
            ),
            AcademicItem(
                institution="+2 Rosera High School (BSEB)",
                subtitle="Class 10 (Secondary) • Rosera, Bihar",
                bullets="Result: 91% | Achievement: Secured 5th Rank in Samastipur District",
                order=3,
            ),
        ])

    if not ResearchItem.objects.exists():
        ResearchItem.objects.bulk_create([
            ResearchItem(
                title="Project Student — Supervisor: Prof. Soumyajit Roy",
                institution="IISER Kolkata",
                bullets="Conducted research on Soft Oxometalates (SOMs) and Polyoxometalates (POMs).\nExplored chemical synthesis and properties of metal-oxide clusters.",
                order=1,
            ),
            ResearchItem(
                title="Research Intern — Supervisor: Prof. Arindam Indra",
                institution="IIT BHU",
                bullets="Electrolysis and catalyst synthesis and design.\nExplored chemical synthesis and properties of single-atom catalyst Co-SxN4−x.",
                order=2,
            ),
            ResearchItem(
                title="AFML (Advanced Functional Materials Laboratory) Student — Supervisor: Prof. Sayan Bhattacharyya",
                institution="IISER Kolkata",
                bullets="Conducted research on advanced functional materials.",
                order=3,
            ),
        ])

    if not SkillCategory.objects.exists():
        SkillCategory.objects.bulk_create([
            SkillCategory(
                category_name="Programming",
                skills="Full-Stack Web Development with Django\nPython\nMachine Learning & Deep Learning (ML & DL)",
                order=1,
            ),
            SkillCategory(
                category_name="Laboratory",
                skills="UV–Vis Spectroscopy\nTitration\nChemical Synthesis\nGaussian\nData Analysis",
                order=2,
            ),
        ])

    if not ProjectItem.objects.exists():
        ProjectItem.objects.bulk_create([
            ProjectItem(
                title="Project Title 01",
                status_badge="Need to Update",
                description="Need to update — add a short 1–2 line summary of your chemistry or coding project here.",
                tags="Tag 1, Tag 2",
                order=1,
            ),
            ProjectItem(
                title="Project Title 02",
                status_badge="Need to Update",
                description="Need to update — add a short 1–2 line summary of your chemistry or coding project here.",
                tags="Tag 1, Tag 2",
                order=2,
            ),
            ProjectItem(
                title="Project Title 03",
                status_badge="Need to Update",
                description="Need to update — add a short 1–2 line summary of your chemistry or coding project here.",
                tags="Tag 1, Tag 2",
                order=3,
            ),
            ProjectItem(
                title="Project Title 04",
                status_badge="Need to Update",
                description="Need to update — add a short 1–2 line summary of your chemistry or coding project here.",
                tags="Tag 1, Tag 2",
                order=4,
            ),
        ])

    return profile


def home(request):
    profile = seed_initial_data()
    context = {
        "profile": profile,
        "academics": AcademicItem.objects.all(),
        "research": ResearchItem.objects.all(),
        "skills": SkillCategory.objects.all(),
        "projects": ProjectItem.objects.all(),
        "is_owner": is_authorized_owner(request.user),
    }
    return render(request, "WEB/index.html", context)


def owner_login(request):
    if is_authorized_owner(request.user):
        return redirect("admin_panel")

    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")

        if email not in ALLOWED_ADMIN_EMAILS:
            messages.error(request, "Access denied: This email ID is not authorized.")
            return render(request, "WEB/login.html")

        user_obj = User.objects.filter(email__iexact=email).first()
        if user_obj:
            user = authenticate(request, username=user_obj.username, password=password)
            if user is not None:
                login(request, user)
                return redirect("admin_panel")

        messages.error(request, "Invalid email or password.")

    return render(request, "WEB/login.html")


def owner_logout(request):
    logout(request)
    return redirect("home")


def admin_panel(request):
    if not is_authorized_owner(request.user):
        return redirect("owner_login")

    profile = seed_initial_data()

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "update_profile":
            profile.welcome_tag = request.POST.get("welcome_tag", profile.welcome_tag)
            profile.name = request.POST.get("name", profile.name)
            profile.location = request.POST.get("location", profile.location)
            profile.age = int(request.POST.get("age") or profile.age)
            profile.institutional_email = request.POST.get("institutional_email", profile.institutional_email)
            profile.personal_email = request.POST.get("personal_email", profile.personal_email)
            profile.youtube_channel = request.POST.get("youtube_channel", profile.youtube_channel)
            profile.role_prefix = request.POST.get("role_prefix", profile.role_prefix)
            profile.institution_highlight = request.POST.get("institution_highlight", profile.institution_highlight)
            profile.bio = request.POST.get("bio", profile.bio)
            profile.github_url = request.POST.get("github_url", profile.github_url)
            profile.linkedin_url = request.POST.get("linkedin_url", profile.linkedin_url)
            profile.save()
            messages.success(request, "Profile updated successfully!")

        elif action == "save_academic":
            item_id = request.POST.get("item_id")
            obj = get_object_or_404(AcademicItem, id=item_id) if item_id else AcademicItem()
            obj.institution = request.POST.get("institution", "")
            obj.subtitle = request.POST.get("subtitle", "")
            obj.bullets = request.POST.get("bullets", "")
            obj.order = int(request.POST.get("order") or 0)
            obj.save()
            messages.success(request, "Academic entry saved!")

        elif action == "delete_academic":
            AcademicItem.objects.filter(id=request.POST.get("item_id")).delete()
            messages.success(request, "Academic entry removed.")

        elif action == "save_research":
            item_id = request.POST.get("item_id")
            obj = get_object_or_404(ResearchItem, id=item_id) if item_id else ResearchItem()
            obj.title = request.POST.get("title", "")
            obj.institution = request.POST.get("institution", "")
            obj.bullets = request.POST.get("bullets", "")
            obj.order = int(request.POST.get("order") or 0)
            obj.save()
            messages.success(request, "Research entry saved!")

        elif action == "delete_research":
            ResearchItem.objects.filter(id=request.POST.get("item_id")).delete()
            messages.success(request, "Research entry removed.")

        elif action == "save_skill":
            item_id = request.POST.get("item_id")
            obj = get_object_or_404(SkillCategory, id=item_id) if item_id else SkillCategory()
            obj.category_name = request.POST.get("category_name", "")
            obj.skills = request.POST.get("skills", "")
            obj.order = int(request.POST.get("order") or 0)
            obj.save()
            messages.success(request, "Skillset updated!")

        elif action == "delete_skill":
            SkillCategory.objects.filter(id=request.POST.get("item_id")).delete()
            messages.success(request, "Skill category removed.")

        elif action == "save_project":
            item_id = request.POST.get("item_id")
            obj = get_object_or_404(ProjectItem, id=item_id) if item_id else ProjectItem()
            obj.title = request.POST.get("title", "")
            obj.status_badge = request.POST.get("status_badge", "")
            obj.description = request.POST.get("description", "")
            obj.tags = request.POST.get("tags", "")
            obj.github_link = request.POST.get("github_link", "")
            obj.order = int(request.POST.get("order") or 0)
            obj.save()
            messages.success(request, "Project saved!")

        elif action == "delete_project":
            ProjectItem.objects.filter(id=request.POST.get("item_id")).delete()
            messages.success(request, "Project removed.")

        return redirect("admin_panel")

    return render(request, "WEB/admin_panel.html", {
        "profile": profile,
        "academics": AcademicItem.objects.all(),
        "research": ResearchItem.objects.all(),
        "skills": SkillCategory.objects.all(),
        "projects": ProjectItem.objects.all(),
    })