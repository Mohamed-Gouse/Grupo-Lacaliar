from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class PageSitemap(Sitemap):
    changefreq = "monthly"

    def items(self):
        return [
            "home",
            "company",
            "leadership",
            "business",
            "approach",
            "contact",
            "privacy",
        ]

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        return 1.0 if item == "home" else 0.7
