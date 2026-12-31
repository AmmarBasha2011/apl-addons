"""مولّد تلقائياً — مكتبة addons لـ APL.

مكتبة addons للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية addons، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADDONS_FUNCS = {
    "مكتبة_كلي_كلي_جلب_ريل_دبت_مسار": "addons.cli.cli.get_real_dbt_path",
    "مكتبة_كلي_كلي_مين": "addons.cli.cli.main",
    "مكتبة_واب_واب_اقرأ_واب_إعداد": "addons.wap.wap.read_wap_config",
    "مكتبة_واب_واب_بويلد_ويث_واب": "addons.wap.wap.build_with_wap",
    "مكتبة_واب_واب_جلب_يكسيكوتيد_تابليس": "addons.wap.wap.get_executed_tables",
    "مكتبة_واب_واب_شغّل_ويث_واب": "addons.wap.wap.run_with_wap",
    "مكتبة_ينستال_ينستال_ادون": "addons.install.install_addon",
    "مكتبة_ينستال_ينستال_فروم_بروجيكت": "addons.install.install_from_project",
}

ADDONS_CONSTS = {
    "مكتبة_كلي_لوجير_CYAN": "addons.cli.logger.CYAN",
    "مكتبة_كلي_لوجير_RESET": "addons.cli.logger.RESET",
    "مكتبة_كلي_لوجير_يلو": "addons.cli.logger.YELLOW",
}

IMPORT_MODULES = ['addons', 'addons.cli.cli', 'addons.cli.logger', 'addons.install', 'addons.wap.wap']
IMPORT_CHECK = r"(?<![\w.])(?:addons)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADDONS_HELP = [
    "# addons - مكتبة addons للغة APL",
]

_ADDONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _addons_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADDONS_CONSTS:
        return ADDONS_CONSTS[word]
    if word in ADDONS_FUNCS:
        return ADDONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADDONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADDONS_TOKEN.sub(_addons_replace, text)
