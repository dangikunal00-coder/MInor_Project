from django.urls import path
from . import views

urlpatterns = [
    path('predict/', views.predict_issue, name='predict_issue'),
]
