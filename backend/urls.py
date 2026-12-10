from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path

from website.sitemaps import PageSitemap
from website.views import robots

admin.site.site_header = "Grupo Lacaliar"
admin.site.site_title = "Grupo Lacaliar"
admin.site.index_title = "Site administration"

sitemaps = {"pages": PageSitemap}

urlpatterns = [
    path("admin/", admin.site.urls),
    path("i18n/", include("django.conf.urls.i18n")),
    path("robots.txt", robots, name="robots"),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
    path("", include("website.urls")),
]
