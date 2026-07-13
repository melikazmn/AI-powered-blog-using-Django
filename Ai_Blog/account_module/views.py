from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpRequest
from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.urls import reverse, reverse_lazy
from django.views import View
from django.views.decorators.http import require_POST
from django.views.generic import TemplateView, UpdateView

from .forms import RegisterForm, LoginForm, ForgotPasswordForm, ProfileEditForm
from .models import User
from blog_module.models import Post

class RegisterView(View):
    def get(self, request):
        register_form = RegisterForm()
        context = {
            'register_form': register_form
        }
        return render(request, 'account_module/register.html', context)

    def post(self, request):
        register_form = RegisterForm(request.POST)
        if register_form.is_valid():
            user_email = register_form.cleaned_data.get('email')
            user_password = register_form.cleaned_data.get('password')
            user: bool = User.objects.filter(email__iexact=user_email).exists()
            if user:
                register_form.add_error('email', 'This email already exists')
            else:
                new_user = User(email=user_email,
                                username=user_email)
                new_user.set_password(user_password)
                new_user.save()
                return redirect(reverse('login_page'))

        context = {
            'register_form': register_form
        }
        return render(request, 'account_module/register.html', context)


class LoginView(View):
    def get(self, request):
        login_form = LoginForm()
        context = {
            'login_form': login_form
        }
        return render(request, 'account_module/login.html', context)

    def post(self, request: HttpRequest):
        login_form = LoginForm(request.POST)
        if login_form.is_valid():
            user_email = login_form.cleaned_data.get('email')
            user_password = login_form.cleaned_data.get('password')
            user: User = User.objects.filter(email__iexact=user_email).first()
            if user is not None:
                is_password_correct = user.check_password(user_password)
                if is_password_correct:
                    login(request, user)
                    return redirect(reverse('blog:post_list'))
                else:
                    login_form.add_error('email', 'email or password is wrong')

            else:
                login_form.add_error('email', 'account doesnt exist')

        context = {
            'login_form': login_form
        }
        return render(request, 'account_module/login.html', context)


class ForgetPasswordView(View):
    def get(self, request):
        forget_pass_form = ForgotPasswordForm()
        context={
            'forget_pass_form': forget_pass_form
        }
        return render(request, 'account_module/forgot_password.html', context)

    def post(self, request):
        forget_pass_form = ForgotPasswordForm(request.POST)
        if forget_pass_form.is_valid():
            user_email = forget_pass_form.cleaned_data.get('email')
            user = User.objects.filter(email__iexact=user_email).first()
            if user is not None:
                return render(request, 'account_module/login.html')
                ########
        context = {
            'forget_pass_form': forget_pass_form
        }
        return render(request, 'account_module/forgot_password.html', context)




@require_POST
def logout_view(request):
    logout(request)
    return redirect('account:login_page')

class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'account_module/profile.html'
    login_url = 'account:login_page'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # No related_name was set on Post.author, so the reverse accessor
        # defaults to post_set. Using an explicit filter() here instead so
        # this doesn't silently break if that FK gets a related_name later.
        context['posts'] = Post.objects.filter(author=self.request.user).order_by('-created_at')
        return context


class ProfileEditView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = ProfileEditForm
    template_name = 'account_module/profile_edit.html'
    login_url = 'account:login_page'
    success_url = reverse_lazy('account:profile_page')

    def get_object(self, queryset=None):
        # Always edit the logged-in user's own profile — never someone else's,
        # regardless of what's in the URL.
        return self.request.user

    def form_valid(self, form):
        messages.success(self.request, 'Profile updated successfully!')
        return super().form_valid(form)

