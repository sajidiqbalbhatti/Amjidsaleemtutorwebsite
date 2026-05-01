from django.views.generic import TemplateView
from django.contrib import messages
from django.shortcuts import redirect
from .models import Contact


class home (TemplateView):
    template_name = "core/home.html"

    def post(self, request, *args, **kwargs):

        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        Contact.objects.create(
            full_name=full_name,
            email=email,
            subject=subject,
            message=message,
        )
        messages.success(request, "Your message has been sent successfully!")

        return redirect("home")