"""مولّد تلقائياً — مكتبة pyesedb لـ APL.

مكتبة pyesedb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyesedb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYESEDB_FUNCS = {
    "باي_إس_إي_دي_بي_افتح": "pyesedb.open",
    "باي_إس_إي_دي_بي_افتح_ملف_وبجيكت": "pyesedb.open_file_object",
    "باي_إس_إي_دي_بي_تابل": "pyesedb.table",
    "باي_إس_إي_دي_بي_تابل_جلب_اسم": "pyesedb.table.get_name",
    "باي_إس_إي_دي_بي_تابل_جلب_تيمبلات_اسم": "pyesedb.table.get_template_name",
    "باي_إس_إي_دي_بي_تابل_جلب_رقم_من_ريكوردس": "pyesedb.table.get_number_of_records",
    "باي_إس_إي_دي_بي_تابل_جلب_رقم_من_كولومنس": "pyesedb.table.get_number_of_columns",
    "باي_إس_إي_دي_بي_تابل_جلب_ريكورد": "pyesedb.table.get_record",
    "باي_إس_إي_دي_بي_تابل_جلب_كولومن": "pyesedb.table.get_column",
    "باي_إس_إي_دي_بي_تابل_جلب_يدينتيفير": "pyesedb.table.get_identifier",
    "باي_إس_إي_دي_بي_تابليس": "pyesedb.tables",
    "باي_إس_إي_دي_بي_تشيك_ملف_سيجناتور": "pyesedb.check_file_signature",
    "باي_إس_إي_دي_بي_تشيك_ملف_سيجناتور_ملف_وبجيكت": "pyesedb.check_file_signature_file_object",
    "باي_إس_إي_دي_بي_جلب_فيرسيون": "pyesedb.get_version",
    "باي_إس_إي_دي_بي_ريكورد": "pyesedb.record",
    "باي_إس_إي_دي_بي_ريكورد_جلب_رقم_من_قيم": "pyesedb.record.get_number_of_values",
    "باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات": "pyesedb.record.get_value_data",
    "باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات_أعلام": "pyesedb.record.get_value_data_flags",
    "باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات_اس_بولين": "pyesedb.record.get_value_data_as_boolean",
    "باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات_اس_فلوتينج_بوينت": "pyesedb.record.get_value_data_as_floating_point",
    "باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات_اس_لونج_قيمة": "pyesedb.record.get_value_data_as_long_value",
    "باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات_اس_نص": "pyesedb.record.get_value_data_as_string",
    "باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات_اس_ينتيجير": "pyesedb.record.get_value_data_as_integer",
    "باي_إس_إي_دي_بي_ريكورد_جلب_كولومن_اسم": "pyesedb.record.get_column_name",
    "باي_إس_إي_دي_بي_ريكورد_جلب_كولومن_نوع": "pyesedb.record.get_column_type",
    "باي_إس_إي_دي_بي_ريكورد_هل_لونج_قيمة": "pyesedb.record.is_long_value",
    "باي_إس_إي_دي_بي_ريكورد_هل_مولتي_قيمة": "pyesedb.record.is_multi_value",
    "باي_إس_إي_دي_بي_ريكوردس": "pyesedb.records",
    "باي_إس_إي_دي_بي_فهرس": "pyesedb.index",
    "باي_إس_إي_دي_بي_فهرس_جلب_اسم": "pyesedb.index.get_name",
    "باي_إس_إي_دي_بي_فهرس_جلب_رقم_من_ريكوردس": "pyesedb.index.get_number_of_records",
    "باي_إس_إي_دي_بي_فهرس_جلب_ريكورد": "pyesedb.index.get_record",
    "باي_إس_إي_دي_بي_فهرس_جلب_يدينتيفير": "pyesedb.index.get_identifier",
    "باي_إس_إي_دي_بي_قيمة_أعلام": "pyesedb.value_flags",
    "باي_إس_إي_دي_بي_كولومن": "pyesedb.column",
    "باي_إس_إي_دي_بي_كولومن_أنواع": "pyesedb.column_types",
    "باي_إس_إي_دي_بي_كولومن_جلب_اسم": "pyesedb.column.get_name",
    "باي_إس_إي_دي_بي_كولومن_جلب_نوع": "pyesedb.column.get_type",
    "باي_إس_إي_دي_بي_كولومن_جلب_يدينتيفير": "pyesedb.column.get_identifier",
    "باي_إس_إي_دي_بي_كولومنس": "pyesedb.columns",
    "باي_إس_إي_دي_بي_لونج_قيمة": "pyesedb.long_value",
    "باي_إس_إي_دي_بي_لونج_قيمة_جلب_بيانات": "pyesedb.long_value.get_data",
    "باي_إس_إي_دي_بي_لونج_قيمة_جلب_بيانات_اس_نص": "pyesedb.long_value.get_data_as_string",
    "باي_إس_إي_دي_بي_ملف": "pyesedb.file",
    "باي_إس_إي_دي_بي_ملف_أغلق": "pyesedb.file.close",
    "باي_إس_إي_دي_بي_ملف_أنواع": "pyesedb.file_types",
    "باي_إس_إي_دي_بي_ملف_افتح": "pyesedb.file.open",
    "باي_إس_إي_دي_بي_ملف_افتح_ملف_وبجيكت": "pyesedb.file.open_file_object",
    "باي_إس_إي_دي_بي_ملف_جلب_باج_حجم": "pyesedb.file.get_page_size",
    "باي_إس_إي_دي_بي_ملف_جلب_تابل": "pyesedb.file.get_table",
    "باي_إس_إي_دي_بي_ملف_جلب_تابل_حسب_اسم": "pyesedb.file.get_table_by_name",
    "باي_إس_إي_دي_بي_ملف_جلب_رقم_من_تابليس": "pyesedb.file.get_number_of_tables",
    "باي_إس_إي_دي_بي_ملف_جلب_فورمات_فيرسيون": "pyesedb.file.get_format_version",
    "باي_إس_إي_دي_بي_ملف_جلب_كريتيون_فورمات_فيرسيون": "pyesedb.file.get_creation_format_version",
    "باي_إس_إي_دي_بي_ملف_جلب_نوع": "pyesedb.file.get_type",
    "باي_إس_إي_دي_بي_ملف_سيجنال_ابورت": "pyesedb.file.signal_abort",
    "باي_إس_إي_دي_بي_مولتي_قيمة": "pyesedb.multi_value",
    "باي_إس_إي_دي_بي_مولتي_قيمة_جلب_رقم_من_قيم": "pyesedb.multi_value.get_number_of_values",
    "باي_إس_إي_دي_بي_مولتي_قيمة_جلب_قيمة_بيانات": "pyesedb.multi_value.get_value_data",
    "باي_إس_إي_دي_بي_مولتي_قيمة_جلب_قيمة_بيانات_اس_فلوتينج_بوينت": "pyesedb.multi_value.get_value_data_as_floating_point",
    "باي_إس_إي_دي_بي_مولتي_قيمة_جلب_قيمة_بيانات_اس_نص": "pyesedb.multi_value.get_value_data_as_string",
    "باي_إس_إي_دي_بي_مولتي_قيمة_جلب_قيمة_بيانات_اس_ينتيجير": "pyesedb.multi_value.get_value_data_as_integer",
    "باي_إس_إي_دي_بي_ينديكسيس": "pyesedb.indexes",
}

PYESEDB_CONSTS = {
    "باي_إس_إي_دي_بي_قيمة_أعلام_LONG_VALUE": "pyesedb.value_flags.LONG_VALUE",
    "باي_إس_إي_دي_بي_قيمة_أعلام_MULTI_VALUE": "pyesedb.value_flags.MULTI_VALUE",
    "باي_إس_إي_دي_بي_قيمة_أعلام_فاريابل_SIZE": "pyesedb.value_flags.VARIABLE_SIZE",
    "باي_إس_إي_دي_بي_قيمة_أعلام_كومبريسيد": "pyesedb.value_flags.COMPRESSED",
    "باي_إس_إي_دي_بي_كولومن_أنواع_DATE_TIME": "pyesedb.column_types.DATE_TIME",
    "باي_إس_إي_دي_بي_كولومن_أنواع_FLOAT_32BIT": "pyesedb.column_types.FLOAT_32BIT",
    "باي_إس_إي_دي_بي_كولومن_أنواع_GUID": "pyesedb.column_types.GUID",
    "باي_إس_إي_دي_بي_كولومن_أنواع_LARGE_TEXT": "pyesedb.column_types.LARGE_TEXT",
    "باي_إس_إي_دي_بي_كولومن_أنواع_LARGE_بيناري_DATA": "pyesedb.column_types.LARGE_BINARY_DATA",
    "باي_إس_إي_دي_بي_كولومن_أنواع_NULL": "pyesedb.column_types.NULL",
    "باي_إس_إي_دي_بي_كولومن_أنواع_SUPER_LARGE_VALUE": "pyesedb.column_types.SUPER_LARGE_VALUE",
    "باي_إس_إي_دي_بي_كولومن_أنواع_TEXT": "pyesedb.column_types.TEXT",
    "باي_إس_إي_دي_بي_كولومن_أنواع_بولين": "pyesedb.column_types.BOOLEAN",
    "باي_إس_إي_دي_بي_كولومن_أنواع_بيناري_DATA": "pyesedb.column_types.BINARY_DATA",
    "باي_إس_إي_دي_بي_كولومن_أنواع_داوبل_64BIT": "pyesedb.column_types.DOUBLE_64BIT",
    "باي_إس_إي_دي_بي_كولومن_أنواع_كورينسي": "pyesedb.column_types.CURRENCY",
    "باي_إس_إي_دي_بي_كولومن_أنواع_ينتيجير_16BIT_سيجنيد": "pyesedb.column_types.INTEGER_16BIT_SIGNED",
    "باي_إس_إي_دي_بي_كولومن_أنواع_ينتيجير_16BIT_ونسيجنيد": "pyesedb.column_types.INTEGER_16BIT_UNSIGNED",
    "باي_إس_إي_دي_بي_كولومن_أنواع_ينتيجير_32BIT_سيجنيد": "pyesedb.column_types.INTEGER_32BIT_SIGNED",
    "باي_إس_إي_دي_بي_كولومن_أنواع_ينتيجير_32BIT_ونسيجنيد": "pyesedb.column_types.INTEGER_32BIT_UNSIGNED",
    "باي_إس_إي_دي_بي_كولومن_أنواع_ينتيجير_64BIT_سيجنيد": "pyesedb.column_types.INTEGER_64BIT_SIGNED",
    "باي_إس_إي_دي_بي_كولومن_أنواع_ينتيجير_8BIT_ونسيجنيد": "pyesedb.column_types.INTEGER_8BIT_UNSIGNED",
    "باي_إس_إي_دي_بي_ملف_أنواع_داتاباس": "pyesedb.file_types.DATABASE",
    "باي_إس_إي_دي_بي_ملف_أنواع_ستريمينج_FILE": "pyesedb.file_types.STREAMING_FILE",
}

IMPORT_MODULES = ['pyesedb']
IMPORT_CHECK = r"(?<![\w.])(?:pyesedb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYESEDB_HELP = [
    "# pyesedb - مكتبة pyesedb للغة APL",
]

_PYESEDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyesedb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYESEDB_CONSTS:
        return PYESEDB_CONSTS[word]
    if word in PYESEDB_FUNCS:
        return PYESEDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYESEDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYESEDB_TOKEN.sub(_pyesedb_replace, text)
