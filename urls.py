from django.urls import path
from . import views

import utils.transport
import utils.session
urlpatterns = [
    path('', views.getData),
]