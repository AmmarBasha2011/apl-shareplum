"""مولّد تلقائياً — مكتبة shareplum لـ APL.

مكتبة shareplum للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shareplum، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHAREPLUM_FUNCS = {
    "شاريبلوم_ريكويست_هيلبير_بوست": "shareplum.request_helper.post",
    "شاريبلوم_ريكويست_هيلبير_جلب": "shareplum.request_helper.get",
    "شاريبلوم_سوب_سوب": "shareplum.soap.Soap",
    "شاريبلوم_سوب_سوب_أضف_اكتيونس": "shareplum.soap.Soap.add_actions",
    "شاريبلوم_سوب_سوب_أضف_باراميتير": "shareplum.soap.Soap.add_parameter",
    "شاريبلوم_سوب_سوب_أضف_عرض_فيلدس": "shareplum.soap.Soap.add_view_fields",
    "شاريبلوم_سوب_سوب_أضف_كويري": "shareplum.soap.Soap.add_query",
    "شاريبلوم_سيت_سيت": "shareplum.site.Site",
    "شاريبلوم_سيت_فيرسيون": "shareplum.site.Version",
    "شاريبلوم_شاريبلوم_سوب": "shareplum.shareplum.soap",
    "شاريبلوم_شاريبلوم_سوب_أضف_اكتيونس": "shareplum.shareplum.soap.add_actions",
    "شاريبلوم_شاريبلوم_سوب_أضف_باراميتير": "shareplum.shareplum.soap.add_parameter",
    "شاريبلوم_شاريبلوم_سوب_أضف_عرض_فيلدس": "shareplum.shareplum.soap.add_view_fields",
    "شاريبلوم_شاريبلوم_سوب_أضف_كويري": "shareplum.shareplum.soap.add_query",
    "شاريبلوم_شاريبلوم_سيت": "shareplum.shareplum.Site",
    "شاريبلوم_شاريبلوم_سيت_أضف_قائمة": "shareplum.shareplum.Site.AddList",
    "شاريبلوم_شاريبلوم_سيت_احذف_قائمة": "shareplum.shareplum.Site.DeleteList",
    "شاريبلوم_شاريبلوم_سيت_جلب_قائمة_كوليكتيون": "shareplum.shareplum.Site.GetListCollection",
    "شاريبلوم_شاريبلوم_سيت_جلب_وسيرس": "shareplum.shareplum.Site.GetUsers",
    "شاريبلوم_شاريبلوم_سيت_قائمة": "shareplum.shareplum.Site.List",
    "شاريبلوم_شاريبلوم_وفيك_365": "shareplum.shareplum.Office365",
    "شاريبلوم_شاريبلوم_وفيك_365_جلب_سيكوريتي_توكين": "shareplum.shareplum.Office365.GetSecurityToken",
    "شاريبلوم_شاريبلوم_وفيك_365_جلب_كوكيس": "shareplum.shareplum.Office365.GetCookies",
    "شاريبلوم_قائمة_قاموس_تشانجيس": "shareplum.ListDict.changes",
    "شاريبلوم_قائمة_قاموس_تشانجيس_2": "shareplum.list_dict.changes",
    "شاريبلوم_قائمة_قاموس_فريد": "shareplum.ListDict.unique",
    "شاريبلوم_قائمة_قاموس_فريد_2": "shareplum.list_dict.unique",
    "شاريبلوم_قائمة_قاموس_فول_قاموس": "shareplum.ListDict.full_dict",
    "شاريبلوم_قائمة_قاموس_فول_قاموس_2": "shareplum.list_dict.full_dict",
    "شاريبلوم_وفيك_365_وفيك_365": "shareplum.office365.Office365",
    "شاريبلوم_وفيك_365_وفيك_365_جلب_سيكوريتي_توكين": "shareplum.office365.Office365.GetSecurityToken",
    "شاريبلوم_وفيك_365_وفيك_365_جلب_سيكوريتي_توكين_2": "shareplum.office365.Office365.get_security_token",
    "شاريبلوم_وفيك_365_وفيك_365_جلب_كوكيس": "shareplum.office365.Office365.GetCookies",
    "شاريبلوم_وفيك_365_وفيك_365_جلب_كوكيس_2": "shareplum.office365.Office365.get_cookies",
    "شاريبلوم_يرورس_شاريبلوم_خطأ": "shareplum.errors.ShareplumError",
    "شاريبلوم_يرورس_شاريبلوم_ريكويست_خطأ": "shareplum.errors.ShareplumRequestError",
}

SHAREPLUM_CONSTS = {
}

IMPORT_MODULES = ['shareplum', 'shareplum.ListDict', 'shareplum.errors', 'shareplum.list_dict', 'shareplum.office365', 'shareplum.request_helper', 'shareplum.shareplum', 'shareplum.site', 'shareplum.soap']
IMPORT_CHECK = r"(?<![\w.])(?:shareplum)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHAREPLUM_HELP = [
    "# shareplum - مكتبة shareplum للغة APL",
]

_SHAREPLUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shareplum_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHAREPLUM_CONSTS:
        return SHAREPLUM_CONSTS[word]
    if word in SHAREPLUM_FUNCS:
        return SHAREPLUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHAREPLUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHAREPLUM_TOKEN.sub(_shareplum_replace, text)
