"""مولّد تلقائياً — مكتبة googletrans لـ APL.

مكتبة googletrans للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية googletrans، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GOOGLETRANS_FUNCS = {
    "جوجليترانس_جتوكين_توكين_اكويرير": "googletrans.gtoken.TokenAcquirer",
    "جوجليترانس_جتوكين_توكين_اكويرير_اكوير": "googletrans.gtoken.TokenAcquirer.acquire",
    "جوجليترانس_جتوكين_توكين_اكويرير_دو": "googletrans.gtoken.TokenAcquirer.do",
    "جوجليترانس_كلينت_ترانسلاتور": "googletrans.client.Translator",
    "جوجليترانس_كلينت_ترانسلاتور_بويلد_ريكويست": "googletrans.client.Translator.build_request",
    "جوجليترانس_كلينت_ترانسلاتور_ترانسلات": "googletrans.client.Translator.translate",
    "جوجليترانس_كلينت_ترانسلاتور_ديتيكت": "googletrans.client.Translator.detect",
    "جوجليترانس_موديلس_أساس": "googletrans.models.Base",
    "جوجليترانس_موديلس_ترانسلاتيد": "googletrans.models.Translated",
    "جوجليترانس_موديلس_ديتيكتيد": "googletrans.models.Detected",
    "جوجليترانس_وتيلس_بويلد_بارامس": "googletrans.utils.build_params",
    "جوجليترانس_وتيلس_جلب_عناصر": "googletrans.utils.get_items",
    "جوجليترانس_وتيلس_رشيفت": "googletrans.utils.rshift",
    "جوجليترانس_وتيلس_فورمات_جسون": "googletrans.utils.format_json",
    "جوجليترانس_وتيلس_ليجاسي_فورمات_جسون": "googletrans.utils.legacy_format_json",
}

GOOGLETRANS_CONSTS = {
    "جوجليترانس_كلينت_افتراضي_RAISE_استثناء": "googletrans.client.DEFAULT_RAISE_EXCEPTION",
    "جوجليترانس_كلينت_افتراضي_USER_AGENT": "googletrans.client.DEFAULT_USER_AGENT",
    "جوجليترانس_كونستانتس_افتراضي_RAISE_استثناء": "googletrans.constants.DEFAULT_RAISE_EXCEPTION",
    "جوجليترانس_كونستانتس_افتراضي_USER_AGENT": "googletrans.constants.DEFAULT_USER_AGENT",
    "جوجليترانس_ورلس_BASE": "googletrans.urls.BASE",
    "جوجليترانس_ورلس_ترانسلات": "googletrans.urls.TRANSLATE",
}

IMPORT_MODULES = ['googletrans', 'googletrans.client', 'googletrans.constants', 'googletrans.gtoken', 'googletrans.models', 'googletrans.urls', 'googletrans.utils']
IMPORT_CHECK = r"(?<![\w.])(?:googletrans)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GOOGLETRANS_HELP = [
    "# googletrans - مكتبة googletrans للغة APL",
]

_GOOGLETRANS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _googletrans_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GOOGLETRANS_CONSTS:
        return GOOGLETRANS_CONSTS[word]
    if word in GOOGLETRANS_FUNCS:
        return GOOGLETRANS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GOOGLETRANS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GOOGLETRANS_TOKEN.sub(_googletrans_replace, text)
