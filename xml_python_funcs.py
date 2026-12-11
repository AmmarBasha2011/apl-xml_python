"""مولّد تلقائياً — مكتبة xml_python لـ APL.

مكتبة xml_python للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xml_python، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XML_PYTHON_FUNCS = {
    "كسمل_بيثون_بويلدير": "xml_python.Builder",
    "كسمل_بيثون_بويلدير_أضف_بارسير": "xml_python.Builder.add_parser",
    "كسمل_بيثون_بويلدير_أضف_بويلدير": "xml_python.Builder.add_builder",
    "كسمل_بيثون_بويلدير_بارسير": "xml_python.Builder.parser",
    "كسمل_بيثون_بويلدير_بويلد": "xml_python.Builder.build",
    "كسمل_بيثون_بويلدير_خطأ": "xml_python.BuilderError",
    "كسمل_بيثون_بويلدير_هاندل_فيلينام": "xml_python.Builder.handle_filename",
    "كسمل_بيثون_بويلدير_هاندل_ملف": "xml_python.Builder.handle_file",
    "كسمل_بيثون_بويلدير_هاندل_نص": "xml_python.Builder.handle_string",
    "كسمل_بيثون_بويلدير_هاندل_يليمينتس": "xml_python.Builder.handle_elements",
    "كسمل_بيثون_ونهاندليد_يليمينت": "xml_python.UnhandledElement",
}

XML_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['xml_python']
IMPORT_CHECK = r"(?<![\w.])(?:xml_python)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XML_PYTHON_HELP = [
    "# xml_python - مكتبة xml_python للغة APL",
]

_XML_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xml_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XML_PYTHON_CONSTS:
        return XML_PYTHON_CONSTS[word]
    if word in XML_PYTHON_FUNCS:
        return XML_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XML_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XML_PYTHON_TOKEN.sub(_xml_python_replace, text)
