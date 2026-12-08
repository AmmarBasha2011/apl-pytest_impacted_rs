"""مولّد تلقائياً — مكتبة pytest_impacted_rs لـ APL.

مكتبة pytest_impacted_rs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_impacted_rs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_IMPACTED_RS_FUNCS = {
    "بيتيست_يمباكتيد_رس_بيتيست_يمباكتيد_رس_بارس_كل_ديناميك_يمبورتس": "pytest_impacted_rs.pytest_impacted_rs.parse_all_dynamic_imports",
    "بيتيست_يمباكتيد_رس_بيتيست_يمباكتيد_رس_بارس_كل_يمبورتس": "pytest_impacted_rs.pytest_impacted_rs.parse_all_imports",
    "بيتيست_يمباكتيد_رس_بيتيست_يمباكتيد_رس_بارس_كل_يمبورتس_قسّم": "pytest_impacted_rs.pytest_impacted_rs.parse_all_imports_split",
    "بيتيست_يمباكتيد_رس_بيتيست_يمباكتيد_رس_بارس_ملف_يمبورتس": "pytest_impacted_rs.pytest_impacted_rs.parse_file_imports",
    "بيتيست_يمباكتيد_رس_بيتيست_يمباكتيد_رس_بارس_يمبورتس_يتش": "pytest_impacted_rs.pytest_impacted_rs.parse_imports_each",
}

PYTEST_IMPACTED_RS_CONSTS = {
}

IMPORT_MODULES = ['pytest_impacted_rs', 'pytest_impacted_rs.pytest_impacted_rs']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_impacted_rs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_IMPACTED_RS_HELP = [
    "# pytest_impacted_rs - مكتبة pytest_impacted_rs للغة APL",
]

_PYTEST_IMPACTED_RS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_impacted_rs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_IMPACTED_RS_CONSTS:
        return PYTEST_IMPACTED_RS_CONSTS[word]
    if word in PYTEST_IMPACTED_RS_FUNCS:
        return PYTEST_IMPACTED_RS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_IMPACTED_RS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_IMPACTED_RS_TOKEN.sub(_pytest_impacted_rs_replace, text)
