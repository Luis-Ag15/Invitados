from django.urls import path
from .views import HomePageView, SamplePageView, PrivacyPageView, TermsPageView, HowItWorksPageView, AboutPageView

urlpatterns = [
    path('', HomePageView.as_view(), name="home"),
    path('sample/', SamplePageView.as_view(), name="sample"),
    path('privacidad/', PrivacyPageView.as_view(), name="privacy"),
    path('condiciones/', TermsPageView.as_view(), name="terms"),
    path('como-funciona/', HowItWorksPageView.as_view(), name="how_it_works"),
    path('sobre/', AboutPageView.as_view(), name="about"),
]