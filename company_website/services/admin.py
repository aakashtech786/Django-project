
from django.contrib import admin
# Import the Employee model class from the services app
from services.models import Employee

#Register Model Classes
@admin.register(Employee)

#Create ModelAdmin class
class EmployeeAdmin(admin.ModelAdmin):
    #define which fiels to display on the admin interface
    list_display = ('id','empname','empemail','emppass')

#admin.site.register(Employee,EmployeeAdmin)  