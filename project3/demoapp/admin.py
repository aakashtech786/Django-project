from django.contrib import admin
from demoapp.models import Student
# Register your models here.

class Studentadmin(admin.ModelAdmin):
    list_display = ('stuid','stuname','stuemail','stupass')
admin.site.register(Student,Studentadmin)