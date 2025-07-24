from django.urls import path
from .views import *
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('auth/register/', RegisterView.as_view()),
    path('auth/login/', TokenObtainPairView.as_view()),

    path('patients/', PatientList.as_view()),
    path('patients/<int:pk>/', PatientDetail.as_view()),
    path('patients/create/', PatientCreate.as_view()),

    path('doctors/', DoctorListCreate.as_view()),
    path('doctors/<int:pk>/', DoctorDetail.as_view()),

    path('mappings/', MappingCreate.as_view()),
    path('mappings/list/', MappingList.as_view()),
    path('mappings/<int:patient_id>/', MappingByPatient.as_view()),
    path('mappings/<int:pk>/delete/', MappingDelete.as_view()),
   
]
