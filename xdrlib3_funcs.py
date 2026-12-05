"""مولّد تلقائياً — مكتبة xdrlib3 لـ APL.

مكتبة xdrlib3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xdrlib3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XDRLIB3_FUNCS = {
    "كسدرليب_3_باكير": "xdrlib3.Packer",
    "كسدرليب_3_باكير_باك_اري": "xdrlib3.Packer.pack_array",
    "كسدرليب_3_باكير_باك_بايتات": "xdrlib3.Packer.pack_bytes",
    "كسدرليب_3_باكير_باك_داوبل": "xdrlib3.Packer.pack_double",
    "كسدرليب_3_باكير_باك_صحيح": "xdrlib3.Packer.pack_int",
    "كسدرليب_3_باكير_باك_عشري": "xdrlib3.Packer.pack_float",
    "كسدرليب_3_باكير_باك_فاري": "xdrlib3.Packer.pack_farray",
    "كسدرليب_3_باكير_باك_فسترينج": "xdrlib3.Packer.pack_fstring",
    "كسدرليب_3_باكير_باك_فوباكوي": "xdrlib3.Packer.pack_fopaque",
    "كسدرليب_3_باكير_باك_قائمة": "xdrlib3.Packer.pack_list",
    "كسدرليب_3_باكير_باك_منطقي": "xdrlib3.Packer.pack_bool",
    "كسدرليب_3_باكير_باك_نص": "xdrlib3.Packer.pack_string",
    "كسدرليب_3_باكير_باك_هيبير": "xdrlib3.Packer.pack_hyper",
    "كسدرليب_3_باكير_باك_وباكوي": "xdrlib3.Packer.pack_opaque",
    "كسدرليب_3_باكير_باك_وهيبير": "xdrlib3.Packer.pack_uhyper",
    "كسدرليب_3_باكير_باك_وينت": "xdrlib3.Packer.pack_uint",
    "كسدرليب_3_باكير_باك_ينوم": "xdrlib3.Packer.pack_enum",
    "كسدرليب_3_باكير_جلب_بوف": "xdrlib3.Packer.get_buf",
    "كسدرليب_3_باكير_جلب_بوفير": "xdrlib3.Packer.get_buffer",
    "كسدرليب_3_باكير_ريسيت": "xdrlib3.Packer.reset",
    "كسدرليب_3_خطأ": "xdrlib3.Error",
    "كسدرليب_3_ريس_كونفيرسيون_خطأ": "xdrlib3.raise_conversion_error",
    "كسدرليب_3_كونفيرسيون_خطأ": "xdrlib3.ConversionError",
    "كسدرليب_3_ونباكير": "xdrlib3.Unpacker",
    "كسدرليب_3_ونباكير_جلب_بوسيتيون": "xdrlib3.Unpacker.get_position",
    "كسدرليب_3_ونباكير_جلب_بوفير": "xdrlib3.Unpacker.get_buffer",
    "كسدرليب_3_ونباكير_دون": "xdrlib3.Unpacker.done",
    "كسدرليب_3_ونباكير_ريسيت": "xdrlib3.Unpacker.reset",
    "كسدرليب_3_ونباكير_ضبط_بوسيتيون": "xdrlib3.Unpacker.set_position",
    "كسدرليب_3_ونباكير_ونباك_اري": "xdrlib3.Unpacker.unpack_array",
    "كسدرليب_3_ونباكير_ونباك_بايتات": "xdrlib3.Unpacker.unpack_bytes",
    "كسدرليب_3_ونباكير_ونباك_داوبل": "xdrlib3.Unpacker.unpack_double",
    "كسدرليب_3_ونباكير_ونباك_صحيح": "xdrlib3.Unpacker.unpack_int",
    "كسدرليب_3_ونباكير_ونباك_عشري": "xdrlib3.Unpacker.unpack_float",
    "كسدرليب_3_ونباكير_ونباك_فاري": "xdrlib3.Unpacker.unpack_farray",
    "كسدرليب_3_ونباكير_ونباك_فسترينج": "xdrlib3.Unpacker.unpack_fstring",
    "كسدرليب_3_ونباكير_ونباك_فوباكوي": "xdrlib3.Unpacker.unpack_fopaque",
    "كسدرليب_3_ونباكير_ونباك_قائمة": "xdrlib3.Unpacker.unpack_list",
    "كسدرليب_3_ونباكير_ونباك_منطقي": "xdrlib3.Unpacker.unpack_bool",
    "كسدرليب_3_ونباكير_ونباك_نص": "xdrlib3.Unpacker.unpack_string",
    "كسدرليب_3_ونباكير_ونباك_هيبير": "xdrlib3.Unpacker.unpack_hyper",
    "كسدرليب_3_ونباكير_ونباك_وباكوي": "xdrlib3.Unpacker.unpack_opaque",
    "كسدرليب_3_ونباكير_ونباك_وهيبير": "xdrlib3.Unpacker.unpack_uhyper",
    "كسدرليب_3_ونباكير_ونباك_وينت": "xdrlib3.Unpacker.unpack_uint",
    "كسدرليب_3_ونباكير_ونباك_ينوم": "xdrlib3.Unpacker.unpack_enum",
}

XDRLIB3_CONSTS = {
}

IMPORT_MODULES = ['xdrlib3']
IMPORT_CHECK = r"(?<![\w.])(?:xdrlib3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XDRLIB3_HELP = [
    "# xdrlib3 - مكتبة xdrlib3 للغة APL",
]

_XDRLIB3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xdrlib3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XDRLIB3_CONSTS:
        return XDRLIB3_CONSTS[word]
    if word in XDRLIB3_FUNCS:
        return XDRLIB3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XDRLIB3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XDRLIB3_TOKEN.sub(_xdrlib3_replace, text)
