import re

from django import forms
from django.utils.translation import gettext_lazy as _

PHONE_PATTERN = re.compile(r"^[0-9+\s().-]+$")
NAME_PATTERN = re.compile(r"[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ\s.'’-]*")


class ContactForm(forms.Form):
    name = forms.CharField(
        label=_("Name"),
        min_length=2,
        max_length=120,
        widget=forms.TextInput(
            attrs={
                "class": "field-input",
                "autocomplete": "name",
                "placeholder": _("Your name"),
            }
        ),
    )
    email = forms.EmailField(
        label=_("Email"),
        max_length=254,
        widget=forms.EmailInput(
            attrs={
                "class": "field-input",
                "autocomplete": "email",
                "placeholder": "you@example.com",
                "inputmode": "email",
            }
        ),
    )
    phone = forms.CharField(
        label=_("Phone"),
        min_length=7,
        max_length=30,
        widget=forms.TextInput(
            attrs={
                "class": "field-input",
                "autocomplete": "tel",
                "placeholder": "+52",
                "inputmode": "tel",
            }
        ),
    )
    subject = forms.CharField(
        label=_("Subject"),
        min_length=3,
        max_length=160,
        widget=forms.TextInput(
            attrs={
                "class": "field-input",
                "placeholder": _("How can we help?"),
            }
        ),
    )
    message = forms.CharField(
        label=_("Message"),
        min_length=10,
        max_length=5000,
        widget=forms.Textarea(
            attrs={
                "class": "field-input field-textarea",
                "placeholder": _("Your message"),
                "rows": 6,
            }
        ),
    )
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={
                "tabindex": "-1",
                "autocomplete": "off",
            }
        ),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.is_bound:
            return
        for name in self.errors:
            if name == "website":
                continue
            self.fields[name].widget.attrs["aria-invalid"] = "true"
            self.fields[name].widget.attrs["aria-describedby"] = f"id_{name}-error"

    def clean_name(self):
        name = " ".join(self.cleaned_data["name"].split())
        if not NAME_PATTERN.fullmatch(name):
            raise forms.ValidationError(
                _("Enter a name using letters, spaces, apostrophes, or hyphens.")
            )
        return name

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if not PHONE_PATTERN.fullmatch(phone):
            raise forms.ValidationError(_("Use digits and standard phone characters only."))
        digits = re.sub(r"\D", "", phone)
        if len(digits) < 7 or len(digits) > 15:
            raise forms.ValidationError(
                _("Enter a phone number, including the country code if needed.")
            )
        return phone

    def clean_subject(self):
        subject = " ".join(self.cleaned_data["subject"].split())
        if not re.search(r"[A-Za-zÀ-ÿ0-9]", subject):
            raise forms.ValidationError(_("Enter a subject."))
        return subject

    def clean_message(self):
        return self.cleaned_data["message"].strip()

    @property
    def honeypot_tripped(self):
        return bool((self.data.get("website") or "").strip())
