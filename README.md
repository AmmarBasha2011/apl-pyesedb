# مكتبة pyesedb للغة APL

مكتبة pyesedb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyesedb`.

## التثبيت

```
عمار مكتبة تحميل pyesedb
```

أو من داخل مشروعك:

```apl
استورد pyesedb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyesedb`، فلازم تكون متسطبة:

```
pip install libesedb-python
```

## الكلمات اللي بتضيفها

**87 عنصراً عربياً** (الدوال: 63، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_إس_إي_دي_بي_افتح` | `pyesedb.open` | دالة |
| `باي_إس_إي_دي_بي_افتح_ملف_وبجيكت` | `pyesedb.open_file_object` | دالة |
| `باي_إس_إي_دي_بي_تابل` | `pyesedb.table` | دالة |
| `باي_إس_إي_دي_بي_تابل_جلب_اسم` | `pyesedb.table.get_name` | دالة |
| `باي_إس_إي_دي_بي_تابل_جلب_تيمبلات_اسم` | `pyesedb.table.get_template_name` | دالة |
| `باي_إس_إي_دي_بي_تابل_جلب_رقم_من_ريكوردس` | `pyesedb.table.get_number_of_records` | دالة |
| `باي_إس_إي_دي_بي_تابل_جلب_رقم_من_كولومنس` | `pyesedb.table.get_number_of_columns` | دالة |
| `باي_إس_إي_دي_بي_تابل_جلب_ريكورد` | `pyesedb.table.get_record` | دالة |
| `باي_إس_إي_دي_بي_تابل_جلب_كولومن` | `pyesedb.table.get_column` | دالة |
| `باي_إس_إي_دي_بي_تابل_جلب_يدينتيفير` | `pyesedb.table.get_identifier` | دالة |
| `باي_إس_إي_دي_بي_تابليس` | `pyesedb.tables` | دالة |
| `باي_إس_إي_دي_بي_تشيك_ملف_سيجناتور` | `pyesedb.check_file_signature` | دالة |
| `باي_إس_إي_دي_بي_تشيك_ملف_سيجناتور_ملف_وبجيكت` | `pyesedb.check_file_signature_file_object` | دالة |
| `باي_إس_إي_دي_بي_جلب_فيرسيون` | `pyesedb.get_version` | دالة |
| `باي_إس_إي_دي_بي_ريكورد` | `pyesedb.record` | دالة |
| `باي_إس_إي_دي_بي_ريكورد_جلب_رقم_من_قيم` | `pyesedb.record.get_number_of_values` | دالة |
| `باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات` | `pyesedb.record.get_value_data` | دالة |
| `باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات_أعلام` | `pyesedb.record.get_value_data_flags` | دالة |
| `باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات_اس_بولين` | `pyesedb.record.get_value_data_as_boolean` | دالة |
| `باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات_اس_فلوتينج_بوينت` | `pyesedb.record.get_value_data_as_floating_point` | دالة |
| `باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات_اس_لونج_قيمة` | `pyesedb.record.get_value_data_as_long_value` | دالة |
| `باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات_اس_نص` | `pyesedb.record.get_value_data_as_string` | دالة |
| `باي_إس_إي_دي_بي_ريكورد_جلب_قيمة_بيانات_اس_ينتيجير` | `pyesedb.record.get_value_data_as_integer` | دالة |
| `باي_إس_إي_دي_بي_ريكورد_جلب_كولومن_اسم` | `pyesedb.record.get_column_name` | دالة |
| `باي_إس_إي_دي_بي_ريكورد_جلب_كولومن_نوع` | `pyesedb.record.get_column_type` | دالة |
| `باي_إس_إي_دي_بي_ريكورد_هل_لونج_قيمة` | `pyesedb.record.is_long_value` | دالة |
| `باي_إس_إي_دي_بي_ريكورد_هل_مولتي_قيمة` | `pyesedb.record.is_multi_value` | دالة |
| `باي_إس_إي_دي_بي_ريكوردس` | `pyesedb.records` | دالة |
| `باي_إس_إي_دي_بي_فهرس` | `pyesedb.index` | دالة |
| `باي_إس_إي_دي_بي_فهرس_جلب_اسم` | `pyesedb.index.get_name` | دالة |
| `باي_إس_إي_دي_بي_فهرس_جلب_رقم_من_ريكوردس` | `pyesedb.index.get_number_of_records` | دالة |
| `باي_إس_إي_دي_بي_فهرس_جلب_ريكورد` | `pyesedb.index.get_record` | دالة |
| `باي_إس_إي_دي_بي_فهرس_جلب_يدينتيفير` | `pyesedb.index.get_identifier` | دالة |
| `باي_إس_إي_دي_بي_قيمة_أعلام` | `pyesedb.value_flags` | دالة |
| `باي_إس_إي_دي_بي_كولومن` | `pyesedb.column` | دالة |
| `باي_إس_إي_دي_بي_كولومن_أنواع` | `pyesedb.column_types` | دالة |
| `باي_إس_إي_دي_بي_كولومن_جلب_اسم` | `pyesedb.column.get_name` | دالة |
| `باي_إس_إي_دي_بي_كولومن_جلب_نوع` | `pyesedb.column.get_type` | دالة |
| `باي_إس_إي_دي_بي_كولومن_جلب_يدينتيفير` | `pyesedb.column.get_identifier` | دالة |
| `باي_إس_إي_دي_بي_كولومنس` | `pyesedb.columns` | دالة |
| `باي_إس_إي_دي_بي_لونج_قيمة` | `pyesedb.long_value` | دالة |
| `باي_إس_إي_دي_بي_لونج_قيمة_جلب_بيانات` | `pyesedb.long_value.get_data` | دالة |
| `باي_إس_إي_دي_بي_لونج_قيمة_جلب_بيانات_اس_نص` | `pyesedb.long_value.get_data_as_string` | دالة |
| `باي_إس_إي_دي_بي_ملف` | `pyesedb.file` | دالة |
| `باي_إس_إي_دي_بي_ملف_أغلق` | `pyesedb.file.close` | دالة |
| `باي_إس_إي_دي_بي_ملف_أنواع` | `pyesedb.file_types` | دالة |
| `باي_إس_إي_دي_بي_ملف_افتح` | `pyesedb.file.open` | دالة |
| `باي_إس_إي_دي_بي_ملف_افتح_ملف_وبجيكت` | `pyesedb.file.open_file_object` | دالة |
| `باي_إس_إي_دي_بي_ملف_جلب_باج_حجم` | `pyesedb.file.get_page_size` | دالة |
| `باي_إس_إي_دي_بي_ملف_جلب_تابل` | `pyesedb.file.get_table` | دالة |
| `باي_إس_إي_دي_بي_ملف_جلب_تابل_حسب_اسم` | `pyesedb.file.get_table_by_name` | دالة |
| `باي_إس_إي_دي_بي_ملف_جلب_رقم_من_تابليس` | `pyesedb.file.get_number_of_tables` | دالة |
| `باي_إس_إي_دي_بي_ملف_جلب_فورمات_فيرسيون` | `pyesedb.file.get_format_version` | دالة |
| `باي_إس_إي_دي_بي_ملف_جلب_كريتيون_فورمات_فيرسيون` | `pyesedb.file.get_creation_format_version` | دالة |
| `باي_إس_إي_دي_بي_ملف_جلب_نوع` | `pyesedb.file.get_type` | دالة |
| `باي_إس_إي_دي_بي_ملف_سيجنال_ابورت` | `pyesedb.file.signal_abort` | دالة |
| `باي_إس_إي_دي_بي_مولتي_قيمة` | `pyesedb.multi_value` | دالة |
| `باي_إس_إي_دي_بي_مولتي_قيمة_جلب_رقم_من_قيم` | `pyesedb.multi_value.get_number_of_values` | دالة |
| `باي_إس_إي_دي_بي_مولتي_قيمة_جلب_قيمة_بيانات` | `pyesedb.multi_value.get_value_data` | دالة |
| `باي_إس_إي_دي_بي_مولتي_قيمة_جلب_قيمة_بيانات_اس_فلوتينج_بوينت` | `pyesedb.multi_value.get_value_data_as_floating_point` | دالة |
| `باي_إس_إي_دي_بي_مولتي_قيمة_جلب_قيمة_بيانات_اس_نص` | `pyesedb.multi_value.get_value_data_as_string` | دالة |
| `باي_إس_إي_دي_بي_مولتي_قيمة_جلب_قيمة_بيانات_اس_ينتيجير` | `pyesedb.multi_value.get_value_data_as_integer` | دالة |
| `باي_إس_إي_دي_بي_ينديكسيس` | `pyesedb.indexes` | دالة |
| `باي_إس_إي_دي_بي_قيمة_أعلام_LONG_VALUE` | `pyesedb.value_flags.LONG_VALUE` | ثابت |
| `باي_إس_إي_دي_بي_قيمة_أعلام_MULTI_VALUE` | `pyesedb.value_flags.MULTI_VALUE` | ثابت |
| `باي_إس_إي_دي_بي_قيمة_أعلام_فاريابل_SIZE` | `pyesedb.value_flags.VARIABLE_SIZE` | ثابت |
| `باي_إس_إي_دي_بي_قيمة_أعلام_كومبريسيد` | `pyesedb.value_flags.COMPRESSED` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_DATE_TIME` | `pyesedb.column_types.DATE_TIME` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_FLOAT_32BIT` | `pyesedb.column_types.FLOAT_32BIT` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_GUID` | `pyesedb.column_types.GUID` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_LARGE_TEXT` | `pyesedb.column_types.LARGE_TEXT` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_LARGE_بيناري_DATA` | `pyesedb.column_types.LARGE_BINARY_DATA` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_NULL` | `pyesedb.column_types.NULL` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_SUPER_LARGE_VALUE` | `pyesedb.column_types.SUPER_LARGE_VALUE` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_TEXT` | `pyesedb.column_types.TEXT` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_بولين` | `pyesedb.column_types.BOOLEAN` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_بيناري_DATA` | `pyesedb.column_types.BINARY_DATA` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_داوبل_64BIT` | `pyesedb.column_types.DOUBLE_64BIT` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_كورينسي` | `pyesedb.column_types.CURRENCY` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_ينتيجير_16BIT_سيجنيد` | `pyesedb.column_types.INTEGER_16BIT_SIGNED` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_ينتيجير_16BIT_ونسيجنيد` | `pyesedb.column_types.INTEGER_16BIT_UNSIGNED` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_ينتيجير_32BIT_سيجنيد` | `pyesedb.column_types.INTEGER_32BIT_SIGNED` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_ينتيجير_32BIT_ونسيجنيد` | `pyesedb.column_types.INTEGER_32BIT_UNSIGNED` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_ينتيجير_64BIT_سيجنيد` | `pyesedb.column_types.INTEGER_64BIT_SIGNED` | ثابت |
| `باي_إس_إي_دي_بي_كولومن_أنواع_ينتيجير_8BIT_ونسيجنيد` | `pyesedb.column_types.INTEGER_8BIT_UNSIGNED` | ثابت |
| `باي_إس_إي_دي_بي_ملف_أنواع_داتاباس` | `pyesedb.file_types.DATABASE` | ثابت |
| `باي_إس_إي_دي_بي_ملف_أنواع_ستريمينج_FILE` | `pyesedb.file_types.STREAMING_FILE` | ثابت |
