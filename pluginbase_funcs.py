"""مولّد تلقائياً — مكتبة pluginbase لـ APL.

مكتبة pluginbase للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pluginbase، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLUGINBASE_FUNCS = {
    "بلوجينباس_بلوجين_أساس": "pluginbase.PluginBase",
    "بلوجينباس_بلوجين_أساس_حالة": "pluginbase.PluginBaseState",
    "بلوجينباس_بلوجين_أساس_ماك_بلوجين_ساورك": "pluginbase.PluginBase.make_plugin_source",
    "بلوجينباس_بلوجين_ساورك": "pluginbase.PluginSource",
    "بلوجينباس_بلوجين_ساورك_افتح_ريساورك": "pluginbase.PluginSource.open_resource",
    "بلوجينباس_بلوجين_ساورك_حمّل_بلوجين": "pluginbase.PluginSource.load_plugin",
    "بلوجينباس_بلوجين_ساورك_قائمة_بلوجينس": "pluginbase.PluginSource.list_plugins",
    "بلوجينباس_بلوجين_ساورك_كلينوب": "pluginbase.PluginSource.cleanup",
    "بلوجينباس_جلب_بلوجين_ساورك": "pluginbase.get_plugin_source",
    "بلوجينباس_جلب_سيرتشباث": "pluginbase.get_searchpath",
}

PLUGINBASE_CONSTS = {
    "بلوجينباس_PY2": "pluginbase.PY2",
}

IMPORT_MODULES = ['pluginbase']
IMPORT_CHECK = r"(?<![\w.])(?:pluginbase)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLUGINBASE_HELP = [
    "# pluginbase - مكتبة pluginbase للغة APL",
]

_PLUGINBASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pluginbase_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLUGINBASE_CONSTS:
        return PLUGINBASE_CONSTS[word]
    if word in PLUGINBASE_FUNCS:
        return PLUGINBASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLUGINBASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLUGINBASE_TOKEN.sub(_pluginbase_replace, text)
