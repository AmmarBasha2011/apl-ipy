"""مولّد تلقائياً — مكتبة ipy لـ APL.

مكتبة IPy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية IPy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPY_FUNCS = {
    "I_بي_IP": "IPy.IP",
    "I_بي_IP_اعكس_اسم": "IPy.IP.reverseName",
    "I_بي_IP_اعكس_ناميس": "IPy.IP.reverseNames",
    "I_بي_IP_برودكاست": "IPy.IP.broadcast",
    "I_بي_IP_جلب_ماك": "IPy.IP.get_mac",
    "I_بي_IP_ضبط": "IPy.IPSet",
    "I_بي_IP_ضبط_أضف": "IPy.IPSet.add",
    "I_بي_IP_ضبط_تجاهل": "IPy.IPSet.discard",
    "I_بي_IP_ضبط_طول": "IPy.IPSet.len",
    "I_بي_IP_ضبط_وبتيميز": "IPy.IPSet.optimize",
    "I_بي_IP_ضبط_يسديسجوينت": "IPy.IPSet.isdisjoint",
    "I_بي_IP_ف_46_طبّق": "IPy.IP.v46map",
    "I_بي_IP_ماك_نيت": "IPy.IP.make_net",
    "I_بي_IP_نيت": "IPy.IP.net",
    "I_بي_IP_نيتماسك": "IPy.IP.netmask",
    "I_بي_I_بينت": "IPy.IPint",
    "I_بي_I_بينت_برودكاست": "IPy.IPint.broadcast",
    "I_بي_I_بينت_بريفيكسلين": "IPy.IPint.prefixlen",
    "I_بي_I_بينت_صحيح": "IPy.IPint.int",
    "I_بي_I_بينت_طول": "IPy.IPint.len",
    "I_بي_I_بينت_فيرسيون": "IPy.IPint.version",
    "I_بي_I_بينت_نص_بين": "IPy.IPint.strBin",
    "I_بي_I_بينت_نص_ديك": "IPy.IPint.strDec",
    "I_بي_I_بينت_نص_فولسيز": "IPy.IPint.strFullsize",
    "I_بي_I_بينت_نص_كومبريسيد": "IPy.IPint.strCompressed",
    "I_بي_I_بينت_نص_نورمال": "IPy.IPint.strNormal",
    "I_بي_I_بينت_نص_نيتماسك": "IPy.IPint.strNetmask",
    "I_بي_I_بينت_نص_هيكس": "IPy.IPint.strHex",
    "I_بي_I_بينت_نيت": "IPy.IPint.net",
    "I_بي_I_بينت_نيتماسك": "IPy.IPint.netmask",
    "I_بي_I_بينت_وفيرلابس": "IPy.IPint.overlaps",
    "I_بي_I_بينت_يبتيب": "IPy.IPint.iptype",
    "I_بي_بارس_ادريس": "IPy.parseAddress",
    "I_بي_صحيح_إلى_يب": "IPy.intToIp",
}

IPY_CONSTS = {
    "I_بي_IPV6_MAP_MASK": "IPy.IPV6_MAP_MASK",
    "I_بي_IPV6_TEST_MAP": "IPy.IPV6_TEST_MAP",
    "I_بي_MAX_IPV4_ادريس": "IPy.MAX_IPV4_ADDRESS",
    "I_بي_MAX_IPV6_ادريس": "IPy.MAX_IPV6_ADDRESS",
}

IMPORT_MODULES = ['IPy']
IMPORT_CHECK = r"(?<![\w.])(?:IPy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPY_HELP = [
    "# ipy - مكتبة IPy للغة APL",
]

_IPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPY_CONSTS:
        return IPY_CONSTS[word]
    if word in IPY_FUNCS:
        return IPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPY_TOKEN.sub(_ipy_replace, text)
