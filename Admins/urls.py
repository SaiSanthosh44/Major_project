from django.urls import path
from Admins.views import *

urlpatterns = [
    path('adminhome/', adminhome, name='adminhome'),
    path('admin_update_userstatus/<int:user_id>/', admin_update_userstatus, name='admin_update_userstatus'),
    path('adminhrhome/', adminhrhome, name='adminhrhome'),
    path('admin_update_hrstatus/<int:user_id>/', admin_update_hrstatus, name='admin_update_hrstatus'),
]