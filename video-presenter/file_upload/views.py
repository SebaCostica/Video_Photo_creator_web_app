import secrets

from django.contrib.auth.mixins import UserPassesTestMixin, LoginRequiredMixin
from django.core.mail import EmailMultiAlternatives
from django.http import HttpResponseRedirect
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView, TemplateView

from file_upload.forms import UploadFileForm
from file_upload.models import FileUpload, Serviciu, VimeoLinks
from users.models import UserExtend
from users.views import get_common_data


class FileListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = FileUpload
    template_name = 'file_upload/file_upload_list.html'
    context_object_name = 'files'

    def test_func(self):
        return self.request.user.groups.filter(name='Client').exists()

    def get_context_data(self, *, object_list=None, **kwargs):
        files = FileUpload.objects.filter(assigned_user_id=self.request.user.id)
        context = {}
        file_dicts = []
        for file in files:
            file: FileUpload = file
            file_dicts.append({

                'file': file.file,
                'creator': file.creator,
                'upload_date': file.upload_date,
                'visibility_date': file.visibility_date,
                'assigned_user': file.assigned_user,
                'file_name': f'{file.file.url[8:]}',
                'availability': file_availability(file)
            })
        context[self.context_object_name] = file_dicts
        context = get_common_data(self.request, context)
        return context


def file_availability(file_upload: FileUpload):
    availability = file_upload.visibility_date - timezone.now()
    return int(availability.days)


class FileListCreatorView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = FileUpload
    template_name = 'file_upload/creator_upload_list.html'
    context_object_name = 'file_uploads'

    # def get_context_data(self, *, object_list=None, **kwargs):
    #     context = super().get_context_data()
    #     files = context[self.context_object_name]
    #     file_upload_dicts = []
    #     for file_upload in files:
    #         file_upload: FileUpload = file_upload
    #         file_upload_dicts.append({
    #
    #             'file_upload': file_upload.file,
    #             'creator': file_upload.creator,
    #             'upload_date': file_upload.upload_date,
    #             'visibility_date': file_upload.visibility_date,
    #             'assigned_user': file_upload.assigned_user,
    #             'file_name': f'{file_upload.file.url[8:]}'
    #
    #         })
    #     context[self.context_object_name] = file_upload_dicts
    #     context = get_common_data(self.request, context)
    #     return context

    def test_func(self):
        return self.request.user.groups.filter(name='Creator').exists()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context


class FileUploadCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = FileUpload
    template_name = 'file_upload/file_upload_create.html'
    form_class = UploadFileForm
    success_url = reverse_lazy('creator_upload_list')

    def form_valid(self, form):
        print('form_valid')
        form.instance.creator = UserExtend.objects.get(id=self.request.user.id)
        email_to = form.instance.assigned_user.email
        name = form.instance.assigned_user.get_full_name()
        print(email_to)
        image_url = form.instance.file.url
        print(image_url)
        token = secrets.token_urlsafe(16)
        while FileUpload.objects.filter(token=token).count() > 0:
            token = secrets.token_urlsafe(16)
        form.instance.token = token

        is_valid = super(FileUploadCreateView, self).form_valid(form)

        send_email = self.request.POST['send_email']
        print(send_email)

        if send_email == 'on':
            send_file_upload_mail(email_to, name)

        return is_valid

    def test_func(self):
        return self.request.user.groups.filter(name='Creator').exists()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context


class FileUploadUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    template_name = 'file_upload/file_upload_update.html'
    model = FileUpload
    fields = ['visibility_date', 'assigned_user', 'token']
    success_url = reverse_lazy('creator_upload_list')

    def test_func(self):
        return self.request.user.groups.filter(name='Creator').exists()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context


class FileUploadDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    template_name = 'file_upload/file_delete.html'
    model = FileUpload
    context_object_name = 'file_upload'
    success_url = reverse_lazy('creator_upload_list')

    def test_func(self):
        return self.request.user.groups.filter(name='Creator').exists()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context


class ServiciuCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    template_name = 'file_upload/create_serviciu.html'
    fields = '__all__'
    model = Serviciu
    context_object_name = 'serviciu'
    success_url = reverse_lazy('list_service')

    def test_func(self):
        return self.request.user.groups.filter(name='Creator').exists()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context


class ServiciuListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    template_name = 'file_upload/servicu_list.html'
    model = Serviciu
    context_object_name = 'servicii'

    def test_func(self):
        return self.request.user.groups.filter(name='Creator').exists()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context


class ServiciuUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    template_name = 'file_upload/update_serviciu.html'
    model = Serviciu
    fields = '__all__'
    success_url = reverse_lazy('list_service')

    def test_func(self):
        return self.request.user.groups.filter(name='Creator').exists()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context


class ServiciuDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    template_name = 'file_upload/delete_serviciu.html'
    model = Serviciu
    context_object_name = 'serviciu'
    success_url = reverse_lazy('list_service')

    def test_func(self):
        return self.request.user.groups.filter(name='Creator').exists()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context


def send_file_upload_mail(email_to, name):
    print('sending mail')
    subject, from_email = 'Comanda d-voastra este gata', 'testdjango2021romania.gmail.com'
    text_content = f'Draga {name} comanda d-voastra este gata. Va rugam sa urmati urmatorul link: http://127.0.0.1:8000/login/ sa va logati in cont:..'
    msg = EmailMultiAlternatives(subject, text_content, from_email, [email_to])
    msg.send(fail_silently=False)
    print('mail sent')


def send_warning_email():
    print("sending emails")
    file_uploads = FileUpload.objects.all()
    file_uploads_with_availbilities = map(
        lambda file_upload: {'file_upload': file_upload, 'availability': file_availability(file_upload)}, file_uploads)
    expiring_files_with_availbilites = filter(
        lambda f_with_a: 7 >= f_with_a['availability'] > 0,
        file_uploads_with_availbilities)
    expired_files_with_availbilites = filter(lambda f_with_a: f_with_a['availability'] <= 0,
                                             file_uploads_with_availbilities)
    expiring_file_uploads = map(get_file_upload, expiring_files_with_availbilites)
    expired_file_uploads = map(lambda f_with_a: f_with_a['file_upload'], expired_files_with_availbilites)
    for file_upload in expiring_file_uploads:
        file_upload: FileUpload = file_upload
        if file_upload.sent_warning_mail == False:
            warning_mail_compose(file_upload.assigned_user.email, file_upload.assigned_user.get_full_name())
            file_upload.sent_warning_mail = True
            file_upload.save()
    # rename_file(expired_file_uploads)
    print('emails sent')


def warning_mail_compose(email_to, name):
    subject, from_email = 'Comanda d-voastra este gata', 'testdjango2021romania.gmail.com'
    text_content = f'Draga {name} Linkul de download expira in maximum 7 zile, va rugam sa le downloada-ti pana atunci.'
    msg = EmailMultiAlternatives(subject, text_content, from_email, [email_to])
    msg.send(fail_silently=False)


def get_file_upload(f_with_a):
    return f_with_a['file_upload']


# def rename_file(expired_file_uploads):
#     print('start delete')
#     for file_upload in expired_file_uploads:
#         if path.exists(file_upload.file.url):
#             src = path.realpath(file_upload.file.url)
#             os.rename(file_upload.file, f'exp_{file_upload.file}')
#         print(file_upload.file.url)
#     print('done delete')


class ServiciuDetailView(LoginRequiredMixin, UserPassesTestMixin,DetailView):
    template_name = 'file_upload/serviciu_details_1.html'
    model = Serviciu
    context_object_name = 'serviciu'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context

    def test_func(self):
        return self.request.user.groups.filter(name='Creator').exists()


def download_file_by_token_view(request):
    if request.method == 'POST':
        token = request.POST.get('token')
        file_uploads = FileUpload.objects.filter(token=token)

        if file_uploads.count() > 0:
            return HttpResponseRedirect(f'/token-download/{file_uploads[0].id}/')
        else:
            return redirect(reverse_lazy('home'))
    context = get_common_data(request)
    return render(request, 'file_upload/token.html', context)


class TokenPage(DetailView):
    template_name = 'file_upload/token_file_download.html'
    model = FileUpload
    context_object_name = 'file'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context


class VimeoCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    template_name = 'file_upload/vimeo_create.html'
    model = VimeoLinks
    fields = '__all__'
    context_object_name = 'link'
    success_url = reverse_lazy('vimeo_links')


    def test_func(self):
        return self.request.user.groups.filter(name='Creator').exists()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context




class VimeoListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    template_name = 'file_upload/vimeo_detail.html'
    model = VimeoLinks
    context_object_name = 'links'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context

    def test_func(self):
        return self.request.user.groups.filter(name='Creator').exists()


class VimeoDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    template_name = 'file_upload/vimeo_delete.html'
    model = VimeoLinks
    context_object_name = 'link'
    success_url = reverse_lazy('vimeo_links')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = get_common_data(self.request, context)
        return context

    def test_func(self):
        return self.request.user.groups.filter(name='Creator').exists()
