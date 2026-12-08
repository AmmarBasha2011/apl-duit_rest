"""مولّد تلقائياً — مكتبة duit_rest لـ APL.

مكتبة duit_rest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية duit_rest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DUIT_REST_FUNCS = {
    "دويت_ريست_REST_راوت_REST_راوت": "duit_rest.RESTRoute.RESTRoute",
    "دويت_ريست_REST_سيرفيك_REST_سيرفيك": "duit_rest.RESTService.RESTService",
    "دويت_ريست_REST_سيرفيك_REST_سيرفيك_أضف_داتافيلد_يندبوينت": "duit_rest.RESTService.RESTService.add_datafield_endpoint",
    "دويت_ريست_REST_سيرفيك_REST_سيرفيك_أضف_راوت": "duit_rest.RESTService.RESTService.add_route",
    "دويت_ريست_REST_سيرفيك_REST_سيرفيك_أضف_راوت_يندبوينت": "duit_rest.RESTService.RESTService.add_route_endpoint",
    "دويت_ريست_REST_سيرفيك_REST_سيرفيك_شغّل": "duit_rest.RESTService.RESTService.run",
    "دويت_ريست_REST_يندبوينت_REST_يندبوينت": "duit_rest.RESTEndpoint.RESTEndpoint",
}

DUIT_REST_CONSTS = {
    "دويت_ريست_REST_ROUTE_انوتاتيون_اتريبوت_NAME": "duit_rest.REST_ROUTE_ANNOTATION_ATTRIBUTE_NAME",
    "دويت_ريست_REST_يندبوينت_REST_ROUTE_انوتاتيون_اتريبوت_NAME": "duit_rest.RESTEndpoint.REST_ROUTE_ANNOTATION_ATTRIBUTE_NAME",
}

IMPORT_MODULES = ['duit_rest', 'duit_rest.RESTEndpoint', 'duit_rest.RESTRoute', 'duit_rest.RESTService']
IMPORT_CHECK = r"(?<![\w.])(?:duit_rest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DUIT_REST_HELP = [
    "# duit_rest - مكتبة duit_rest للغة APL",
]

_DUIT_REST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _duit_rest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DUIT_REST_CONSTS:
        return DUIT_REST_CONSTS[word]
    if word in DUIT_REST_FUNCS:
        return DUIT_REST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DUIT_REST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DUIT_REST_TOKEN.sub(_duit_rest_replace, text)
