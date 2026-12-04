"""مولّد تلقائياً — مكتبة python_frontmatter لـ APL.

مكتبة frontmatter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية frontmatter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_FRONTMATTER_FUNCS = {
    "فرونتماتير_افتراضي_هاندليرس_JSON_هاندلير": "frontmatter.default_handlers.JSONHandler",
    "فرونتماتير_افتراضي_هاندليرس_JSON_هاندلير_حمّل": "frontmatter.default_handlers.JSONHandler.load",
    "فرونتماتير_افتراضي_هاندليرس_JSON_هاندلير_قسّم": "frontmatter.default_handlers.JSONHandler.split",
    "فرونتماتير_افتراضي_هاندليرس_JSON_هاندلير_يكسبورت": "frontmatter.default_handlers.JSONHandler.export",
    "فرونتماتير_افتراضي_هاندليرس_TOML_هاندلير": "frontmatter.default_handlers.TOMLHandler",
    "فرونتماتير_افتراضي_هاندليرس_TOML_هاندلير_حمّل": "frontmatter.default_handlers.TOMLHandler.load",
    "فرونتماتير_افتراضي_هاندليرس_TOML_هاندلير_يكسبورت": "frontmatter.default_handlers.TOMLHandler.export",
    "فرونتماتير_افتراضي_هاندليرس_YAML_هاندلير": "frontmatter.default_handlers.YAMLHandler",
    "فرونتماتير_افتراضي_هاندليرس_YAML_هاندلير_حمّل": "frontmatter.default_handlers.YAMLHandler.load",
    "فرونتماتير_افتراضي_هاندليرس_YAML_هاندلير_يكسبورت": "frontmatter.default_handlers.YAMLHandler.export",
    "فرونتماتير_افتراضي_هاندليرس_أساس_هاندلير": "frontmatter.default_handlers.BaseHandler",
    "فرونتماتير_افتراضي_هاندليرس_أساس_هاندلير_حمّل": "frontmatter.default_handlers.BaseHandler.load",
    "فرونتماتير_افتراضي_هاندليرس_أساس_هاندلير_ديتيكت": "frontmatter.default_handlers.BaseHandler.detect",
    "فرونتماتير_افتراضي_هاندليرس_أساس_هاندلير_فورمات": "frontmatter.default_handlers.BaseHandler.format",
    "فرونتماتير_افتراضي_هاندليرس_أساس_هاندلير_قسّم": "frontmatter.default_handlers.BaseHandler.split",
    "فرونتماتير_افتراضي_هاندليرس_أساس_هاندلير_يكسبورت": "frontmatter.default_handlers.BaseHandler.export",
    "فرونتماتير_بارس": "frontmatter.parse",
    "فرونتماتير_بوست": "frontmatter.Post",
    "فرونتماتير_بوست_إلى_قاموس": "frontmatter.Post.to_dict",
    "فرونتماتير_بوست_جلب": "frontmatter.Post.get",
    "فرونتماتير_بوست_قيم": "frontmatter.Post.values",
    "فرونتماتير_بوست_مفاتيح": "frontmatter.Post.keys",
    "فرونتماتير_تشيك": "frontmatter.check",
    "فرونتماتير_تشيكس": "frontmatter.checks",
    "فرونتماتير_حمّل": "frontmatter.load",
    "فرونتماتير_دومبس": "frontmatter.dumps",
    "فرونتماتير_ديتيكت_فورمات": "frontmatter.detect_format",
    "فرونتماتير_فرّغ": "frontmatter.dump",
    "فرونتماتير_لودس": "frontmatter.loads",
    "فرونتماتير_وتيل_كان_افتح": "frontmatter.util.can_open",
    "فرونتماتير_وتيل_هل_ريدابل": "frontmatter.util.is_readable",
    "فرونتماتير_وتيل_هل_وريتابل": "frontmatter.util.is_writable",
    "فرونتماتير_وتيل_و": "frontmatter.util.u",
}

PYTHON_FRONTMATTER_CONSTS = {
    "فرونتماتير_TYPE_تشيكينج": "frontmatter.TYPE_CHECKING",
    "فرونتماتير_افتراضي_هاندليرس_JSON_هاندلير_END_ديليميتير": "frontmatter.default_handlers.JSONHandler.END_DELIMITER",
    "فرونتماتير_افتراضي_هاندليرس_JSON_هاندلير_START_ديليميتير": "frontmatter.default_handlers.JSONHandler.START_DELIMITER",
    "فرونتماتير_افتراضي_هاندليرس_TOML_هاندلير_END_ديليميتير": "frontmatter.default_handlers.TOMLHandler.END_DELIMITER",
    "فرونتماتير_افتراضي_هاندليرس_TOML_هاندلير_START_ديليميتير": "frontmatter.default_handlers.TOMLHandler.START_DELIMITER",
    "فرونتماتير_افتراضي_هاندليرس_TYPE_تشيكينج": "frontmatter.default_handlers.TYPE_CHECKING",
    "فرونتماتير_افتراضي_هاندليرس_YAML_هاندلير_END_ديليميتير": "frontmatter.default_handlers.YAMLHandler.END_DELIMITER",
    "فرونتماتير_افتراضي_هاندليرس_YAML_هاندلير_START_ديليميتير": "frontmatter.default_handlers.YAMLHandler.START_DELIMITER",
    "فرونتماتير_افتراضي_هاندليرس_افتراضي_POST_تيمبلات": "frontmatter.default_handlers.DEFAULT_POST_TEMPLATE",
}

IMPORT_MODULES = ['frontmatter', 'frontmatter.default_handlers', 'frontmatter.util']
IMPORT_CHECK = r"(?<![\w.])(?:frontmatter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_FRONTMATTER_HELP = [
    "# python_frontmatter - مكتبة frontmatter للغة APL",
]

_PYTHON_FRONTMATTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_frontmatter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_FRONTMATTER_CONSTS:
        return PYTHON_FRONTMATTER_CONSTS[word]
    if word in PYTHON_FRONTMATTER_FUNCS:
        return PYTHON_FRONTMATTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_FRONTMATTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_FRONTMATTER_TOKEN.sub(_python_frontmatter_replace, text)
