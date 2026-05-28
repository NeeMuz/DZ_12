from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from .models import Article

class ProfileView(LoginRequiredMixin, TemplateView):
    login_url = '/admin/login/'
    template_name = "profile.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["user"] = self.request.user
        ctx["articles"] = Article.objects.filter(author=self.request.user)
        return ctx
