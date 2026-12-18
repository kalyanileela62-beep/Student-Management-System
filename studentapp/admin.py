from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll_number', 'email', 'phone_number', 'department')
    search_fields = ('name', 'roll_number', 'email', 'department')
    ordering = ('name', 'roll_number')
