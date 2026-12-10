import logging

from django.contrib import messages
from django.core.mail import EmailMessage
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.decorators.http import require_GET

from .content import CONTACT, PAGES, person_structured_data
from .forms import ContactForm
from .models import ContactInquiry

logger = logging.getLogger(__name__)


def render_page(request, page_id, template, **extra):
    context = {"page_id": page_id, "page": PAGES[page_id], **extra}
    return render(request, template, context)


def home(request):
    return render_page(request, "home", "pages/home.html")


def company(request):
    return render_page(request, "company", "pages/company.html")


def leadership(request):
    return render_page(
        request,
        "leadership",
        "pages/leadership.html",
        person_jsonld=person_structured_data(),
    )


def business(request):
    return render_page(request, "business", "pages/business.html")


def approach(request):
    return render_page(request, "approach", "pages/approach.html")


def _send_inquiry_email(inquiry):
    recipient = CONTACT["email"]
    if not recipient:
        logger.warning("Contact inquiry email skipped: no recipient configured.")
        return

    body = "\n".join(
        [
            f"Name: {inquiry.name}",
            f"Email: {inquiry.email}",
            f"Phone: {inquiry.phone}",
            f"Subject: {inquiry.subject}",
            "",
            inquiry.message,
        ]
    )
    email = EmailMessage(
        subject=f"Grupo Lacaliar inquiry: {inquiry.subject}",
        body=body,
        to=[recipient],
        reply_to=[inquiry.email],
    )
    email.send(fail_silently=False)


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            if not form.honeypot_tripped:
                inquiry = ContactInquiry.objects.create(
                    name=form.cleaned_data["name"],
                    email=form.cleaned_data["email"],
                    phone=form.cleaned_data["phone"],
                    subject=form.cleaned_data["subject"],
                    message=form.cleaned_data["message"],
                )
                try:
                    _send_inquiry_email(inquiry)
                except Exception:
                    logger.exception("Failed to email contact inquiry %s", inquiry.pk)
            messages.success(request, _("Thank you. Your message has been received."))
            return redirect(reverse("contact"))
    else:
        form = ContactForm()
    return render_page(request, "contact", "pages/contact.html", form=form)


def privacy(request):
    return render_page(request, "privacy", "pages/privacy.html")


@require_GET
def robots(request):
    sitemap_url = request.build_absolute_uri(reverse("sitemap"))
    body = "\n".join(
        [
            "User-agent: *",
            "Allow: /",
            f"Sitemap: {sitemap_url}",
            "",
        ]
    )
    return HttpResponse(body, content_type="text/plain; charset=utf-8")
