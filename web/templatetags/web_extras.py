"""Small template filters shared by the web templates."""

from django import template

register = template.Library()


@register.filter
def get_item(mapping, key):
    """Return ``mapping[key]`` for dictionary lookups in templates."""
    if hasattr(mapping, "get"):
        return mapping.get(key, "")
    try:
        return mapping[key]
    except (KeyError, TypeError):
        return ""
