"""مولّد تلقائياً — مكتبة datumesh لـ APL.

مكتبة datumesh للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datumesh، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATUMESH_FUNCS = {
    "داتوميش_بارس_جسون": "datumesh.parse_json",
    "داتوميش_جكس": "datumesh.jcs",
    "داتوميش_ريسولفيد_ونيت": "datumesh.resolved_unit",
    "داتوميش_ريسيبت_بيلود": "datumesh.receipt_payload",
    "داتوميش_ريسيبت_هاش": "datumesh.receipt_hash",
    "داتوميش_سيل_هاش": "datumesh.cell_hash",
    "داتوميش_شريحة_يد": "datumesh.slice_id",
    "داتوميش_شريحة_ينتري": "datumesh.slice_entry",
    "داتوميش_فونكتيون_هاش": "datumesh.function_hash",
    "داتوميش_كانونيكاليز": "datumesh.canonicalize",
    "داتوميش_ميمبيرس_هاش": "datumesh.members_hash",
}

DATUMESH_CONSTS = {
    "داتوميش_MESH_WELL_KNOWN_PATH": "datumesh.MESH_WELL_KNOWN_PATH",
    "داتوميش_SPEC_فيرسيون": "datumesh.SPEC_VERSION",
}

IMPORT_MODULES = ['datumesh']
IMPORT_CHECK = r"(?<![\w.])(?:datumesh)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATUMESH_HELP = [
    "# datumesh - مكتبة datumesh للغة APL",
]

_DATUMESH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datumesh_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATUMESH_CONSTS:
        return DATUMESH_CONSTS[word]
    if word in DATUMESH_FUNCS:
        return DATUMESH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATUMESH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATUMESH_TOKEN.sub(_datumesh_replace, text)
