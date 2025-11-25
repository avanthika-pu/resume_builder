from django.db import models
from django.contrib.auth.models import User

class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="resumes")
    title = models.CharField(max_length=100)
    summary = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'title')

    def __str__(self):
        return self.title

class Education(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name="education")
    institution = models.CharField(max_length=255)
    degree = models.CharField(max_length=255)
    start_year = models.IntegerField()
    end_year = models.IntegerField()
    description = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        if self.end_year < self.elf.start_year:
            raise ValueError("End year should be after start year")
        super().save(*args, **kwargs)

class Experience(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name="experience")
    company = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    start_date = models.DateField()
    end_date = models.DateField()
    description = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        if self.end_date < self.start_date:
            raise ValueError("End Date cannot be before the Start Date")
        super().save(*args, **kwargs)
    
class Skill(models.Model):
    PROFICIENCY_CHOICE = [('Beginner', 'Beginner'), ('Intermediate', 'Intermediate'),('Expert', 'Expert')]
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name="skills")
    name = models.CharField(max_length=100)
    proficiency = models.CharField(max_length=20, choices=PROFICIENCY_CHOICE)

    def __str__(self):
        return f"{self.name} ({self.proficiency})"









