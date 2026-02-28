# news/templatetags/censor.py

from django import template
import re

register = template.Library()

@register.filter(name='censor')
def censor(value):
    if not isinstance(value, str):
        raise TypeError("Фильтр 'censor' применяется только к строкам")
    bad_words = ['редиска', 'свинья', 'дурак', 'злюка']
    def replace(match):
        word = match.group()
        return word[0] + '*' * (len(word) - 1)
    pattern = r'\b([А-ЯA-Z][а-яa-z]*|[а-яa-z]+)\b'
    def substitute(match):
        word = match.group()
        for bad in bad_words:
            if word.lower() == bad:
                return replace(match)
        return word
    return re.sub(pattern, substitute, value)