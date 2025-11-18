from django.urls import path
from ai_model import views as ai_views  # 👈 import your ai_model views

urlpatterns = [
    # existing paths ...
    path("predict/", ai_views.predict_issue, name="predict_issue"),  # 👈 add this
]
