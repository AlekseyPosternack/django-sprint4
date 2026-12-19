from django.http import HttpResponse
from django.template import loader
from django.views.generic import TemplateView


class AboutView(TemplateView):
    template_name = 'pages/about.html'


class RulesView(TemplateView):
    template_name = 'pages/rules.html'


def csrf_failure(request, reason=''):
    return HttpResponse(loader.render_to_string('pages/403csrf.html', request=request), status=403)


def page_not_found(request, exception):
    return HttpResponse(loader.render_to_string('pages/404.html', request=request), status=404)


def server_error(request):
    return HttpResponse(loader.render_to_string('pages/500.html', request=request), status=500)
