"""مولّد تلقائياً — مكتبة fiobank لـ APL.

مكتبة fiobank للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fiobank، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FIOBANK_FUNCS = {
    "فيو_بانك_فيوبانك_فيو_بانك": "fiobank.fiobank.FioBank",
    "فيو_بانك_فيوبانك_فيو_بانك_آخر": "fiobank.fiobank.FioBank.last",
    "فيو_بانك_فيوبانك_فيو_بانك_آخر_ترانساكتيونس": "fiobank.fiobank.FioBank.last_transactions",
    "فيو_بانك_فيوبانك_فيو_بانك_آخر_ستاتيمينت": "fiobank.fiobank.FioBank.last_statement",
    "فيو_بانك_فيوبانك_فيو_بانك_بيريود": "fiobank.fiobank.FioBank.period",
    "فيو_بانك_فيوبانك_فيو_بانك_ترانساكتيونس": "fiobank.fiobank.FioBank.transactions",
    "فيو_بانك_فيوبانك_فيو_بانك_ستاتيمينت": "fiobank.fiobank.FioBank.statement",
    "فيو_بانك_فيوبانك_فيو_بانك_معلومات": "fiobank.fiobank.FioBank.info",
    "فيو_بانك_موديلس_ترانساكتيون": "fiobank.models.Transaction",
    "فيو_بانك_موديلس_معلومات": "fiobank.models.Info",
    "فيو_بانك_موديلس_موني_نوع": "fiobank.models.money_type",
    "فيو_بانك_وتيلس_سانيتيز_قيمة": "fiobank.utils.sanitize_value",
    "فيو_بانك_وتيلس_كويرك_اماونت": "fiobank.utils.coerce_amount",
    "فيو_بانك_وتيلس_كويرك_تاريخ": "fiobank.utils.coerce_date",
    "فيو_بانك_يكسيبتيونس_ثروتلينج_خطأ": "fiobank.exceptions.ThrottlingError",
}

FIOBANK_CONSTS = {
}

IMPORT_MODULES = ['fiobank', 'fiobank.exceptions', 'fiobank.fiobank', 'fiobank.models', 'fiobank.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fiobank)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FIOBANK_HELP = [
    "# fiobank - مكتبة fiobank للغة APL",
]

_FIOBANK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fiobank_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FIOBANK_CONSTS:
        return FIOBANK_CONSTS[word]
    if word in FIOBANK_FUNCS:
        return FIOBANK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FIOBANK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FIOBANK_TOKEN.sub(_fiobank_replace, text)
