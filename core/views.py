from django.views.generic.base import TemplateView
from django.shortcuts import render


class HomePageView(TemplateView):
    template_name = "core/home.html"

    def get(self, request, *args, **kwargs):
        return render(request, self.template_name, {'title':"mi super luis"})      
    
    

class SamplePageView(TemplateView):
    template_name = "core/sample.html"


class PrivacyPageView(TemplateView):
    template_name = "core/privacy.html"


class TermsPageView(TemplateView):
    template_name = "core/terms.html"


class HowItWorksPageView(TemplateView):
    template_name = "core/how_it_works.html"


class AboutPageView(TemplateView):
    template_name = "core/about.html"