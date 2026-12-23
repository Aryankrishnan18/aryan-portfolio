from django.db import models


class Profile(models.Model):
    welcome_tag = models.CharField(max_length=100, default="Welcome to My Personal Website")
    name = models.CharField(max_length=100, default="Aryan Krishnan")
    location = models.CharField(max_length=120, default="Darbhanga, Bihar, India")
    age = models.PositiveIntegerField(default=20)
    institutional_email = models.EmailField(default="ak24ms070@iiserkol.ac.in")
    personal_email = models.EmailField(default="imaryankrishnan@gmail.com")
    youtube_channel = models.CharField(max_length=80, default="ScienSER")
    role_prefix = models.CharField(
        max_length=200,
        default="Chemistry Major pursuing an integrated BS–MS dual degree at the"
    )
    institution_highlight = models.CharField(
        max_length=200,
        default="Indian Institute of Science Education and Research (IISER) Kolkata"
    )
    bio = models.TextField(
        default="I am passionate about exploring the fascinating world of chemistry and its applications in various fields. My academic journey has provided me with a strong foundation in chemical principles, laboratory techniques, solid-state chemistry and catalyst design, quantum & kinetics, and research methodologies."
    )
    github_url = models.URLField(default="https://github.com/Aryankrishnan18")
    linkedin_url = models.URLField(default="https://www.linkedin.com/in/aryan-krishnan-2698b5355/")

    def __str__(self):
        return self.name


class AcademicItem(models.Model):
    institution = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200)
    bullets = models.TextField(help_text="One bullet point per line")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def bullet_list(self):
        return [line.strip() for line in self.bullets.splitlines() if line.strip()]


class ResearchItem(models.Model):
    title = models.CharField(max_length=220)
    institution = models.CharField(max_length=150)
    bullets = models.TextField(help_text="One bullet point per line")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def bullet_list(self):
        return [line.strip() for line in self.bullets.splitlines() if line.strip()]


class SkillCategory(models.Model):
    category_name = models.CharField(max_length=100)
    skills = models.TextField(help_text="One skill per line")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def skill_list(self):
        return [line.strip() for line in self.skills.splitlines() if line.strip()]


class ProjectItem(models.Model):
    title = models.CharField(max_length=150)
    status_badge = models.CharField(max_length=50, default="Need to Update")
    description = models.TextField()
    tags = models.CharField(max_length=200, help_text="Comma-separated tags")
    github_link = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def tag_list(self):
        return [t.strip() for t in self.tags.split(',') if t.strip()]