from django.conf import settings
from django.http import HttpResponsePermanentRedirect


class CanonicalHostRedirectMiddleware:
    """
    Permanently redirect the Render hostname to the official canonical domain.

    The destination host always comes from settings (CANONICAL_HOST), never from
    the request Host header, so open-redirect attacks are not possible here.
    """

    def __init__(self, get_response):
        self.get_response = get_response
        self.canonical_host = getattr(settings, "CANONICAL_HOST", "grupolacaliar.com").lower()
        hosts = {
            host.strip().lower()
            for host in getattr(
                settings,
                "CANONICAL_REDIRECT_HOSTS",
                ("grupolacaliar.onrender.com",),
            )
            if host and host.strip()
        }
        render_hostname = getattr(settings, "RENDER_EXTERNAL_HOSTNAME", None)
        if render_hostname:
            hosts.add(render_hostname.strip().lower())
        hosts.discard(self.canonical_host)
        self.redirect_hosts = hosts

    def __call__(self, request):
        host = request.get_host().split(":", 1)[0].lower()
        if host in self.redirect_hosts:
            destination = f"https://{self.canonical_host}{request.get_full_path()}"
            return HttpResponsePermanentRedirect(destination)
        return self.get_response(request)
