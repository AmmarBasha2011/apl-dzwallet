"""مولّد تلقائياً — مكتبة dzwallet لـ APL.

مكتبة dzwallet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dzwallet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DZWALLET_FUNCS = {
    "دزواليت_كلينت_إلى_فورم": "dzwallet.client.to_form",
    "دزواليت_كلينت_افتراضي_ترانسبورت": "dzwallet.client.default_transport",
    "دزواليت_كلينت_بارس_يبن_فورم": "dzwallet.client.parse_ipn_form",
    "دزواليت_كلينت_بيمينت_ستاتوس": "dzwallet.client.PaymentStatus",
    "دزواليت_كلينت_بيمينت_لينك": "dzwallet.client.PaymentLink",
    "دزواليت_كلينت_دز_واليت": "dzwallet.client.DzWallet",
    "دزواليت_كلينت_دز_واليت_إنشاء_بيمينت_لينك": "dzwallet.client.DzWallet.create_payment_link",
    "دزواليت_كلينت_دز_واليت_بيمينت_ستاتوس": "dzwallet.client.DzWallet.payment_status",
    "دزواليت_كلينت_دز_واليت_بيمينت_لينك": "dzwallet.client.DzWallet.payment_link",
    "دزواليت_كلينت_دز_واليت_جديد_يدينتيفير": "dzwallet.client.DzWallet.new_identifier",
    "دزواليت_كلينت_دز_واليت_ريكتيفات_بيمينت_لينك": "dzwallet.client.DzWallet.reactivate_payment_link",
    "دزواليت_كلينت_دز_واليت_سيجناتور": "dzwallet.client.DzWallet.signature",
    "دزواليت_كلينت_دز_واليت_فيريفي_نوتيفيكاتيون": "dzwallet.client.DzWallet.verify_notification",
    "دزواليت_كلينت_دز_واليت_فيريفي_ويبهوك": "dzwallet.client.DzWallet.verify_webhook",
    "دزواليت_كلينت_دز_واليت_فيريفي_يبن": "dzwallet.client.DzWallet.verify_ipn",
    "دزواليت_كلينت_دز_واليت_ينيتيات_بيمينت": "dzwallet.client.DzWallet.initiate_payment",
    "دزواليت_كلينت_يبن": "dzwallet.client.Ipn",
    "دزواليت_يرورس_ابي_خطأ": "dzwallet.errors.ApiError",
    "دزواليت_يرورس_دز_واليت_خطأ": "dzwallet.errors.DzWalletError",
    "دزواليت_يرورس_كونفيجوراتيون_خطأ": "dzwallet.errors.ConfigurationError",
    "دزواليت_يرورس_كونيكتيون_فيليد": "dzwallet.errors.ConnectionFailed",
    "دزواليت_يرورس_ينفاليد_سيجناتور_خطأ": "dzwallet.errors.InvalidSignatureError",
}

DZWALLET_CONSTS = {
}

IMPORT_MODULES = ['dzwallet', 'dzwallet.client', 'dzwallet.errors']
IMPORT_CHECK = r"(?<![\w.])(?:dzwallet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DZWALLET_HELP = [
    "# dzwallet - مكتبة dzwallet للغة APL",
]

_DZWALLET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dzwallet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DZWALLET_CONSTS:
        return DZWALLET_CONSTS[word]
    if word in DZWALLET_FUNCS:
        return DZWALLET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DZWALLET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DZWALLET_TOKEN.sub(_dzwallet_replace, text)
