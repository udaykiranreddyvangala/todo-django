from django.urls import path,include
from . import views
urlpatterns=[
    path('',views.home,name='home-page'),
    path('register/',views.registerpage,name='register-page'),
    path('login/',views.loginpage,name='login-page'),
    path('delete-task/<str:name>',views.delete_task,name='delete'),
    path('update/<str:name>',views.update,name='update'),
    path('logout/',views.logout_view,name='logout'),
]