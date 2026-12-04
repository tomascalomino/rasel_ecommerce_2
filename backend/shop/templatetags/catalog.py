import re

from django import template


register = template.Library()


@register.filter
def display_product_name(value):
    name = re.sub(r"(\d)\s*[x×]\s*(?=\d+\s*ml\b)", r"\1 × ", value, flags=re.IGNORECASE)
    return re.sub(r"(\d)\s*ml\b", "\\1\u00a0ml", name, flags=re.IGNORECASE)
