from django.urls import path
from services import views

urlpatterns = [
 path( 'Employeeinfo/', views.service,name='pageinfo')   

]

  