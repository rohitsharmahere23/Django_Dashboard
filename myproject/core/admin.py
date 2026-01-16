from django.contrib import admin
from .models import Student, Course


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'age')
    search_fields = ('name', 'email')
    list_filter = ('age',)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'duration', 'fee')
    search_fields = ('title',)
# Register your models here.
