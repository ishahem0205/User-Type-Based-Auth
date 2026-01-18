from django.urls import path
from .views import *
urlpatterns = [
    path('',loginPage , name='login' ),
    path('logout/',logoutPage , name='logout' ),
    path('signup/',signupPage , name='signup' ),
    path('home/',homePage , name='home' ),

    path('course/',coursePage , name='course' ),
    path('student/',studentPage , name='student' ),
    path('teacher/',teacherPage , name='teacher' ),
    path('salaryteacher/',salaryteacherPage , name='salary' ),
]