"""مولّد تلقائياً — مكتبة stmtools لـ APL.

مكتبة stmtools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stmtools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STMTOOLS_FUNCS = {
    "ستمتولس_ستم_سباك_وقت_ماتريكس": "stmtools.stm.SpaceTimeMatrix",
    "ستمتولس_ستم_سباك_وقت_ماتريكس_أضف_ميتاداتا": "stmtools.stm.SpaceTimeMatrix.add_metadata",
    "ستمتولس_ستم_سباك_وقت_ماتريكس_جلب_وردير": "stmtools.stm.SpaceTimeMatrix.get_order",
    "ستمتولس_ستم_سباك_وقت_ماتريكس_ريجولات_ديمس": "stmtools.stm.SpaceTimeMatrix.regulate_dims",
    "ستمتولس_ستم_سباك_وقت_ماتريكس_ريجيستير_داتاتيب": "stmtools.stm.SpaceTimeMatrix.register_datatype",
    "ستمتولس_ستم_سباك_وقت_ماتريكس_ريجيستير_ميتاداتا": "stmtools.stm.SpaceTimeMatrix.register_metadata",
    "ستمتولس_ستم_سباك_وقت_ماتريكس_ريوردير": "stmtools.stm.SpaceTimeMatrix.reorder",
    "ستمتولس_ستم_سباك_وقت_ماتريكس_سوبسيت": "stmtools.stm.SpaceTimeMatrix.subset",
    "ستمتولس_ستم_سباك_وقت_ماتريكس_ينريتش_فروم_بوليجون": "stmtools.stm.SpaceTimeMatrix.enrich_from_polygon",
    "ستمتولس_ستم_سباك_وقت_ماتريكس_ينريتش_فروم_داتاسيت": "stmtools.stm.SpaceTimeMatrix.enrich_from_dataset",
    "ستمتولس_ميتاداتا_STM_ميتا_بيانات": "stmtools.metadata.STMMetaData",
    "ستمتولس_وتيلس_كروب": "stmtools.utils.crop",
    "ستمتولس_وتيلس_مونوتونيك_كوردس": "stmtools.utils.monotonic_coords",
}

STMTOOLS_CONSTS = {
}

IMPORT_MODULES = ['stmtools', 'stmtools.metadata', 'stmtools.stm', 'stmtools.utils']
IMPORT_CHECK = r"(?<![\w.])(?:stmtools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STMTOOLS_HELP = [
    "# stmtools - مكتبة stmtools للغة APL",
]

_STMTOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stmtools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STMTOOLS_CONSTS:
        return STMTOOLS_CONSTS[word]
    if word in STMTOOLS_FUNCS:
        return STMTOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STMTOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STMTOOLS_TOKEN.sub(_stmtools_replace, text)
