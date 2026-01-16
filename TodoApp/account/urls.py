from django.urls import path
from account.views import *

urlpatterns=[
    path('userreg',UserRegView.as_view(),name="userreg"),
    path('login',LogView.as_view(),name='login'),
    path('logot',LogOutView.as_view(),name='logout')
    

]