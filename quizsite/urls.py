
from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from quiz import views
urlpatterns=[
 path('admin/',admin.site.urls),
 path('',views.home,name='home'),
 path('quiz/',views.quiz,name='quiz'),
 path('result/',views.result,name='result'),
 path('login/',auth_views.LoginView.as_view(),name='login'),
 path('logout/',auth_views.LogoutView.as_view(),name='logout'),
]
