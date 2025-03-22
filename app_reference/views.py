from django.shortcuts import render
from django.views import View


class AboutUsView(View):
    template_name = 'app_reference/about-us.html'

    def get(self, request):
        return render(request, self.template_name)


class TermsView(View):
    template_name = 'app_reference/terms.html'

    def get(self, request):
        return render(request, self.template_name)

