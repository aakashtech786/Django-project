from django.contrib import admin
from myapp.models import User
# Register your models here.
@admin.register(User)

class StudendAdmin(admin.ModelAdmin):
    list_display =('id','studentname','studentemail','studentpassword')
