from django.urls import path
from api.views import SendEmailRegistrationApiView

urlpatterns = [
    path('signup/', SendEmailRegistrationApiView.as_view()),
]
