"""مولّد تلقائياً — مكتبة mozdebug لـ APL.

مكتبة mozdebug للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mozdebug، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOZDEBUG_FUNCS = {
    "موزديبوج_موزديبوج_بريبيند_ديبوجير_ارجس": "mozdebug.mozdebug.prepend_debugger_args",
    "موزديبوج_موزديبوج_جلب_افتراضي_ديبوجير_اسم": "mozdebug.mozdebug.get_default_debugger_name",
    "موزديبوج_موزديبوج_جلب_افتراضي_فالجريند_ارجس": "mozdebug.mozdebug.get_default_valgrind_args",
    "موزديبوج_موزديبوج_جلب_افتراضي_فالجريند_تول_سبيسيفيك_ارجس": "mozdebug.mozdebug.get_default_valgrind_tool_specific_args",
    "موزديبوج_موزديبوج_جلب_ديبوجير_مسار": "mozdebug.mozdebug.get_debugger_path",
    "موزديبوج_موزديبوج_جلب_ديبوجير_معلومات": "mozdebug.mozdebug.get_debugger_info",
    "موزديبوج_موزديبوج_ديبوجير_سيرتش": "mozdebug.mozdebug.DebuggerSearch",
    "موزديبوج_موزديبوج_ديبوجير_معلومات": "mozdebug.mozdebug.DebuggerInfo",
}

MOZDEBUG_CONSTS = {
}

IMPORT_MODULES = ['mozdebug', 'mozdebug.mozdebug']
IMPORT_CHECK = r"(?<![\w.])(?:mozdebug)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOZDEBUG_HELP = [
    "# mozdebug - مكتبة mozdebug للغة APL",
]

_MOZDEBUG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mozdebug_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOZDEBUG_CONSTS:
        return MOZDEBUG_CONSTS[word]
    if word in MOZDEBUG_FUNCS:
        return MOZDEBUG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOZDEBUG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOZDEBUG_TOKEN.sub(_mozdebug_replace, text)
