import json

from django import template
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter
def jsonld(value):
    payload = json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")
    return mark_safe(payload)


@register.filter
def lookup(mapping, key):
    if mapping is None or key in (None, ""):
        return None
    return mapping.get(key)
