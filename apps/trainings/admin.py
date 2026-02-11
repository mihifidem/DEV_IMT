from django.contrib import admin
from .models import Training, TrainingMaterial


class TrainingMaterialInline(admin.TabularInline):
    model = TrainingMaterial
    extra = 1


@admin.register(Training)
class TrainingAdmin(admin.ModelAdmin):
    list_display = ('title', 'plan_type', 'difficulty_type', 'price', 'is_active')
    prepopulated_fields = {"slug": ("title",)}
    inlines = [TrainingMaterialInline]

from .models import Module, Lesson, UserTraining, LessonProgress


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1


class ModuleInline(admin.TabularInline):
    model = Module
    extra = 1


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    inlines = [LessonInline]


admin.site.register(UserTraining)
admin.site.register(LessonProgress)
