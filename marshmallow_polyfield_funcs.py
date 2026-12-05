"""مولّد تلقائياً — مكتبة marshmallow_polyfield لـ APL.

مكتبة marshmallow_polyfield للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية marshmallow_polyfield، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARSHMALLOW_POLYFIELD_FUNCS = {
    "مارشمالو_بوليفيلد_بوليفيلد_بولي_فيلد": "marshmallow_polyfield.polyfield.PolyField",
    "مارشمالو_بوليفيلد_بوليفيلد_بولي_فيلد_أساس": "marshmallow_polyfield.polyfield.PolyFieldBase",
    "مارشمالو_بوليفيلد_بوليفيلد_بولي_فيلد_أساس_ديسيرياليزاتيون_ستشيما_سيليكتور": "marshmallow_polyfield.polyfield.PolyFieldBase.deserialization_schema_selector",
    "مارشمالو_بوليفيلد_بوليفيلد_بولي_فيلد_أساس_سيرياليزاتيون_ستشيما_سيليكتور": "marshmallow_polyfield.polyfield.PolyFieldBase.serialization_schema_selector",
    "مارشمالو_بوليفيلد_بوليفيلد_بولي_فيلد_ديسيرياليزاتيون_ستشيما_سيليكتور": "marshmallow_polyfield.polyfield.PolyField.deserialization_schema_selector",
    "مارشمالو_بوليفيلد_بوليفيلد_بولي_فيلد_سيرياليزاتيون_ستشيما_سيليكتور": "marshmallow_polyfield.polyfield.PolyField.serialization_schema_selector",
}

MARSHMALLOW_POLYFIELD_CONSTS = {
}

IMPORT_MODULES = ['marshmallow_polyfield', 'marshmallow_polyfield.polyfield']
IMPORT_CHECK = r"(?<![\w.])(?:marshmallow_polyfield)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARSHMALLOW_POLYFIELD_HELP = [
    "# marshmallow_polyfield - مكتبة marshmallow_polyfield للغة APL",
]

_MARSHMALLOW_POLYFIELD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _marshmallow_polyfield_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARSHMALLOW_POLYFIELD_CONSTS:
        return MARSHMALLOW_POLYFIELD_CONSTS[word]
    if word in MARSHMALLOW_POLYFIELD_FUNCS:
        return MARSHMALLOW_POLYFIELD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARSHMALLOW_POLYFIELD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARSHMALLOW_POLYFIELD_TOKEN.sub(_marshmallow_polyfield_replace, text)
