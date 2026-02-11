from django.db import models
from django.utils.text import slugify


class Training(models.Model):

    DIFFICULTY_CHOICES = [
        ('DE', 'Disfunción Eréctil'),
        ('EP', 'Eyaculación Precoz'),
        ('DESEO', 'Bajo Deseo'),
        ('PAREJA', 'Dificultades de Pareja'),
    ]

    PLAN_CHOICES = [
        ('ESSENTIAL', 'Plan Esencial'),
        ('PRO', 'Plan Pro'),
        ('INDIVIDUAL', 'Acompañamiento Individual'),
        ('PAREJA', 'Acompañamiento Pareja'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    difficulty_type = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES)
    plan_type = models.CharField(max_length=20, choices=PLAN_CHOICES)
    price = models.DecimalField(max_digits=8, decimal_places=2)

    includes_email_support = models.BooleanField(default=False)
    includes_session = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Entrenamiento"
        verbose_name_plural = "Entrenamientos"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} - {self.plan_type}"
class TrainingMaterial(models.Model):
    training = models.ForeignKey(Training, on_delete=models.CASCADE, related_name='materials')
    pdf_file = models.FileField(upload_to='trainings/pdfs/', blank=True, null=True)
    video_url = models.URLField(blank=True, null=True)
    audio_file = models.FileField(upload_to='trainings/audios/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Material de Entrenamiento"
        verbose_name_plural = "Materiales de Entrenamiento"

    def __str__(self):
        return f"Material - {self.training.title}"

class Module(models.Model):
    training = models.ForeignKey(Training, on_delete=models.CASCADE, related_name="modules")
    title = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.training.title} - {self.title}"


class Lesson(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=200)
    content = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.module.title} - {self.title}"

from django.conf import settings


class UserTraining(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    training = models.ForeignKey(Training, on_delete=models.CASCADE)
    purchased_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "training")

    def __str__(self):
        return f"{self.user.username} - {self.training.title}"

class LessonProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("user", "lesson")
