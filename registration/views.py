from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.urls import reverse_lazy
from .forms import LoginForm
from django.contrib import messages
from django.views.generic import FormView



class LoginUser(FormView):
    form_class = LoginForm
    template_name = 'registration/login.html'
    success_url = reverse_lazy('menu:menu')  # Default fallback URL

    def form_valid(self, form):
        # Get username and password from the form
        username = form.cleaned_data.get('username')
        password = form.cleaned_data.get('password')

        # Authenticate the user
        user = authenticate(self.request, username=username, password=password)

        if user is not None:
            # Log the user in
            login(self.request, user)
            messages.add_message(self.request, messages.SUCCESS,
                                "You have successfully logged in.", extra_tags='login_success')

            # Redirect to the "next" parameter if it exists
            next_url = self.request.POST.get('next') or self.request.GET.get('next')
            if next_url:
                return redirect(next_url)  # Redirect to the "next" URL
            return redirect(self.get_success_url())

        # If authentication fails, show an error message
        messages.add_message(self.request, messages.ERROR,
                            "Invalid username or password.", extra_tags='login_error')
        return self.form_invalid(form)