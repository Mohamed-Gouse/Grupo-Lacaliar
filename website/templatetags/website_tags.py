import json

from django import template
from django.utils.functional import Promise
from django.utils.safestring import mark_safe

register = template.Library()


def _json_ready(value):
    if isinstance(value, Promise):
        return str(value)
    if isinstance(value, dict):
        return {key: _json_ready(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_ready(item) for item in value]
    return value


@register.filter
def jsonld(value):
    payload = json.dumps(_json_ready(value), ensure_ascii=False).replace("<", "\\u003c")
    return mark_safe(payload)


@register.filter
def lookup(mapping, key):
    if mapping is None or key in (None, ""):
        return None
    return mapping.get(key)
