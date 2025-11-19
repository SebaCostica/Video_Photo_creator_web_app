from django.views.generic import TemplateView

from file_upload.models import Serviciu
from users.views import get_common_data


class HomeTemplateView(TemplateView):
    template_name = 'partials/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data()
        context = get_common_data(self.request, context)
        context['services'] = Serviciu.objects.filter(promoted=True)

        return context
