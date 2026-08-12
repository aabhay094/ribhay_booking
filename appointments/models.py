"""
EDIT GUIDE:
- Appointment model = home page form submissions (client requests)
- Developer model  = Developers page ke cards (Spider aur Riya), Django
  admin se dynamically add/edit/delete ho sakte hain, code chhedne ki
  zaroorat nahi.
Field add/remove karne ke baad hamesha ye 2 command chalao:
    python manage.py makemigrations
    python manage.py migrate
"""
from django.db import models


class Appointment(models.Model):
    PROJECT_TYPE_CHOICES = [
        ('static', 'Static Website'),
        ('dynamic', 'Dynamic Website (Django)'),
        ('ecommerce', 'E-commerce Website'),
        ('portfolio', 'Portfolio Website'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    project_type = models.CharField(max_length=20, choices=PROJECT_TYPE_CHOICES)
    message = models.TextField(blank=True, help_text="Project ke baare me aur detail (optional)")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.get_project_type_display()}"


class Developer(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100, help_text="e.g. Full Stack Developer")
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='developers/', blank=True, null=True)
    email = models.EmailField(blank=True)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0, help_text="Chhota number pehle dikhega")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name
