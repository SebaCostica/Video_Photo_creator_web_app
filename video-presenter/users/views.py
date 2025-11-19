from django.contrib.auth.models import Group
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, TemplateView, DetailView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from file_upload.models import Serviciu
from users.forms import UserExtendForm
from users.models import UserExtend


class UserCreateView(CreateView):
    template_name = 'users/create_user.html'
    form_class = UserExtendForm
    success_url = reverse_lazy('user_created_successfully')

    def form_valid(self, form):
        if self.request.method == 'POST':
            form = UserExtendForm(self.request.POST)
            if form.is_valid():
                user = form.save()
                group = Group.objects.get(name='Client')
                user.groups.add(group)
            return redirect('user_created_successfully')
        else:
            form = UserExtendForm()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context


class UserListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    template_name = 'users/list-user.html'
    model = UserExtend
    context_object_name = 'all_users'

    def test_func(self):
        return self.request.user.groups.filter(name='Creator').exists()

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super(UserListView, self).get_context_data()
        context = get_common_data(self.request, context)
        return context


class UserTemplate(TemplateView):
    template_name = 'users/user_created_successfully.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context


class UserLogin(TemplateView):
    template_name = 'registration/login.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context


def get_common_data(request, context=None):
    if context is None:
        context = {}
    context['is_creator'] = request.user.groups.filter(name='Creator').exists()
    context['is_client'] = request.user.groups.filter(name='Client').exists()
    context['all_servicies'] = Serviciu.objects.all()
    context['users'] = UserExtend.objects.all()

    return context


class UserDetails(LoginRequiredMixin, DetailView):
    template_name = 'users/user_detail.html'
    model = UserExtend
    context_object_name = 'user'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context



class UserUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'users/user_update.html'
    model = UserExtend
    fields = ['first_name', 'last_name', 'email', 'phone']


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context

    def get_success_url(self):
        return f'/user-details/{self.object.id}/'




