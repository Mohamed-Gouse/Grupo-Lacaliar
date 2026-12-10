from django.core import mail
from django.test import TestCase, override_settings

from website.models import ContactInquiry


class SiteContentTests(TestCase):
    def test_home_presents_the_firm_without_invented_figures(self):
        response = self.client.get("/")
        body = response.content.decode()
        self.assertContains(response, "Strategic Real Estate Investments.")
        self.assertContains(response, "Lasting Value.")
        self.assertContains(response, "Strategy follows ownership")
        self.assertContains(response, "info@grupolacaliar.com")
        self.assertNotContains(response, "José Guadalupe Marty Martínez")
        self.assertNotContains(response, "To Be Announced")
        self.assertNotContains(response, "Pending approval")
        self.assertNotContains(response, "Phone:")
        self.assertNotIn("billion", body.lower())
        self.assertNotIn("award", body.lower())
        self.assertNotIn("developer", body.lower())
        self.assertNotContains(response, "$")

    def test_company_distinguishes_net_worth_from_assets(self):
        response = self.client.get("/company/")
        self.assertContains(response, "Net worth")
        self.assertContains(response, "Gross asset value")
        self.assertContains(response, "Av. Paseo de la Reforma 250")
        self.assertNotContains(response, "sample address")
        self.assertNotContains(response, "To Be Announced")
        self.assertNotContains(response, "Pending approval")

    def test_leadership_does_not_invent_people(self):
        response = self.client.get("/leadership/")
        body = response.content.decode()
        self.assertContains(response, "José Guadalupe Marty Martínez")
        self.assertContains(response, "Acquisition, sale, investment, and management are one practice.")
        self.assertContains(response, "Each decision is weighed against the portfolio")
        self.assertContains(response, "Property under the firm")
        self.assertNotContains(response, "Pending approval")
        self.assertNotContains(response, "To Be Announced")
        self.assertNotIn("mba", body.lower())
        self.assertNotIn("harvard", body.lower())

    def test_business_is_not_a_listing_site(self):
        response = self.client.get("/business/")
        self.assertContains(response, "buys, sells, invests in, and manages")
        self.assertNotContains(response, "does not list properties")
        self.assertNotContains(response, "bedrooms")

    def test_contact_page_shows_the_address_and_email(self):
        response = self.client.get("/contact/")
        self.assertContains(response, "Av. Paseo de la Reforma 250")
        self.assertNotContains(response, "sample address")
        self.assertNotContains(response, "must be verified")
        self.assertContains(response, "info@grupolacaliar.com")
        self.assertNotContains(response, "To Be Announced")
        self.assertNotContains(response, "tel:")

    def test_invalid_contact_is_rejected(self):
        response = self.client.post(
            "/contact/",
            {
                "name": "A",
                "email": "not-an-email",
                "phone": "12",
                "subject": "Hi",
                "message": "short",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactInquiry.objects.count(), 0)
        self.assertContains(response, "Please correct the following.")

    def test_valid_contact_is_recorded(self):
        response = self.client.post(
            "/contact/",
            {
                "name": "Ana López",
                "email": "ana@example.com",
                "phone": "+52 55 1234 5678",
                "subject": "Portfolio inquiry",
                "message": "I would like to discuss asset management.",
            },
            follow=True,
        )
        self.assertEqual(response.redirect_chain, [("/contact/", 302)])
        inquiry = ContactInquiry.objects.get()
        self.assertEqual(inquiry.email, "ana@example.com")
        self.assertContains(response, "Your message has been received")
        self.assertEqual(len(mail.outbox), 1)
        sent = mail.outbox[0]
        self.assertEqual(sent.to, ["info@grupolacaliar.com"])
        self.assertEqual(sent.reply_to, ["ana@example.com"])
        self.assertIn("Portfolio inquiry", sent.subject)
        self.assertIn("Ana López", sent.body)
        self.assertIn("I would like to discuss asset management.", sent.body)

    def test_honeypot_is_not_stored(self):
        response = self.client.post(
            "/contact/",
            {
                "name": "Ana López",
                "email": "ana@example.com",
                "phone": "+52 55 1234 5678",
                "subject": "Portfolio inquiry",
                "message": "I would like to discuss asset management.",
                "website": "https://spam.example",
            },
        )
        self.assertRedirects(response, "/contact/")
        self.assertEqual(ContactInquiry.objects.count(), 0)
        self.assertEqual(len(mail.outbox), 0)

    def test_sitemap_and_robots(self):
        self.assertContains(self.client.get("/robots.txt"), "Sitemap:")
        self.assertContains(self.client.get("/sitemap.xml"), "/leadership/")

    @override_settings(DEBUG=False, ALLOWED_HOSTS=["testserver"])
    def test_unknown_page(self):
        response = self.client.get("/not-a-page/")
        self.assertContains(response, "Page not found", status_code=404)


class LanguageSwitcherTests(TestCase):
    def test_default_language_is_english(self):
        response = self.client.get("/")
        self.assertContains(response, "Strategic Real Estate Investments.")
        self.assertContains(response, "Lasting Value.")
        self.assertNotContains(response, "Inversiones inmobiliarias estratégicas.")

    def test_set_language_to_spanish_persists_across_navigation(self):
        switch = self.client.post(
            "/i18n/setlang/",
            {"language": "es", "next": "/"},
        )
        self.assertEqual(switch.status_code, 302)

        home = self.client.get("/")
        self.assertContains(home, "Inversiones inmobiliarias estratégicas.")
        self.assertContains(home, "Valor duradero.")
        self.assertNotContains(home, "Strategic Real Estate Investments.")

        company = self.client.get("/company/")
        self.assertContains(company, "Acerca de Grupo Lacaliar")
        self.assertContains(company, "Patrimonio neto")


class CanonicalHostRedirectTests(TestCase):
    @override_settings(
        ALLOWED_HOSTS=[
            "grupolacaliar.onrender.com",
            "grupolacaliar.com",
            "www.grupolacaliar.com",
            "testserver",
        ],
        CANONICAL_HOST="grupolacaliar.com",
        CANONICAL_REDIRECT_HOSTS=("grupolacaliar.onrender.com",),
        RENDER_EXTERNAL_HOSTNAME="grupolacaliar.onrender.com",
    )
    def test_render_homepage_redirects_to_canonical(self):
        response = self.client.get("/", HTTP_HOST="grupolacaliar.onrender.com")
        self.assertEqual(response.status_code, 301)
        self.assertEqual(response["Location"], "https://grupolacaliar.com/")

    @override_settings(
        ALLOWED_HOSTS=[
            "grupolacaliar.onrender.com",
            "grupolacaliar.com",
            "www.grupolacaliar.com",
        ],
        CANONICAL_HOST="grupolacaliar.com",
        CANONICAL_REDIRECT_HOSTS=("grupolacaliar.onrender.com",),
        RENDER_EXTERNAL_HOSTNAME="grupolacaliar.onrender.com",
    )
    def test_render_nested_path_and_query_are_preserved(self):
        response = self.client.get(
            "/contact/?ref=newsletter&utm=1",
            HTTP_HOST="grupolacaliar.onrender.com",
        )
        self.assertEqual(response.status_code, 301)
        self.assertEqual(
            response["Location"],
            "https://grupolacaliar.com/contact/?ref=newsletter&utm=1",
        )

    @override_settings(
        ALLOWED_HOSTS=[
            "grupolacaliar.onrender.com",
            "grupolacaliar.com",
            "www.grupolacaliar.com",
        ],
        CANONICAL_HOST="grupolacaliar.com",
        CANONICAL_REDIRECT_HOSTS=("grupolacaliar.onrender.com",),
        RENDER_EXTERNAL_HOSTNAME="grupolacaliar.onrender.com",
    )
    def test_official_and_www_hosts_are_not_redirected_by_middleware(self):
        official = self.client.get("/company/", HTTP_HOST="grupolacaliar.com")
        self.assertEqual(official.status_code, 200)

        www = self.client.get("/company/", HTTP_HOST="www.grupolacaliar.com")
        self.assertEqual(www.status_code, 200)
        self.assertNotIn("Location", www)
