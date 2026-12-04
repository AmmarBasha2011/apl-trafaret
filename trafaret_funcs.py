"""مولّد تلقائياً — مكتبة trafaret لـ APL.

مكتبة trafaret للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية trafaret، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRAFARET_FUNCS = {
    "ترافاريت_أساس_أي": "trafaret.base.Any",
    "ترافاريت_أساس_أي_تشيك_قيمة": "trafaret.base.Any.check_value",
    "ترافاريت_أساس_أي_نص": "trafaret.base.AnyString",
    "ترافاريت_أساس_إلى_بايتات": "trafaret.base.ToBytes",
    "ترافاريت_أساس_إلى_بايتات_تشيك_اند_ريتورن": "trafaret.base.ToBytes.check_and_return",
    "ترافاريت_أساس_إلى_تاريخ": "trafaret.base.ToDate",
    "ترافاريت_أساس_إلى_تاريخ_تشيك_اند_ريتورن": "trafaret.base.ToDate.check_and_return",
    "ترافاريت_أساس_إلى_تاريخ_وقت": "trafaret.base.ToDateTime",
    "ترافاريت_أساس_إلى_تاريخ_وقت_تشيك_اند_ريتورن": "trafaret.base.ToDateTime.check_and_return",
    "ترافاريت_أساس_إلى_منطقي": "trafaret.base.ToBool",
    "ترافاريت_أساس_إلى_منطقي_تشيك_اند_ريتورن": "trafaret.base.ToBool.check_and_return",
    "ترافاريت_أساس_اتوم": "trafaret.base.Atom",
    "ترافاريت_أساس_اتوم_تشيك_قيمة": "trafaret.base.Atom.check_value",
    "ترافاريت_أساس_استدعاء": "trafaret.base.Call",
    "ترافاريت_أساس_استدعاء_ترانسفورم": "trafaret.base.Call.transform",
    "ترافاريت_أساس_اند": "trafaret.base.And",
    "ترافاريت_أساس_اند_ترانسفورم": "trafaret.base.And.transform",
    "ترافاريت_أساس_بايتات": "trafaret.base.Bytes",
    "ترافاريت_أساس_تاريخ": "trafaret.base.Date",
    "ترافاريت_أساس_تاريخ_تشيك_اند_ريتورن": "trafaret.base.Date.check_and_return",
    "ترافاريت_أساس_تاريخ_ووقت": "trafaret.base.DateTime",
    "ترافاريت_أساس_تاريخ_ووقت_تشيك_اند_ريتورن": "trafaret.base.DateTime.check_and_return",
    "ترافاريت_أساس_ترافاريت_ميتا": "trafaret.base.TrafaretMeta",
    "ترافاريت_أساس_جوارد": "trafaret.base.guard",
    "ترافاريت_أساس_جوارد_خطأ": "trafaret.base.GuardError",
    "ترافاريت_أساس_ديبريكاتيد": "trafaret.base.deprecated",
    "ترافاريت_أساس_سكوار_براكيتس_ميتا": "trafaret.base.SquareBracketsMeta",
    "ترافاريت_أساس_سوبكلاس": "trafaret.base.Subclass",
    "ترافاريت_أساس_سوبكلاس_تيبينج_تشيكير": "trafaret.base.Subclass.typing_checker",
    "ترافاريت_أساس_صف": "trafaret.base.Tuple",
    "ترافاريت_أساس_صف_ترانسفورم": "trafaret.base.Tuple.transform",
    "ترافاريت_أساس_صف_تشيك_كومون": "trafaret.base.Tuple.check_common",
    "ترافاريت_أساس_عند_خطأ": "trafaret.base.OnError",
    "ترافاريت_أساس_عند_خطأ_ترانسفورم": "trafaret.base.OnError.transform",
    "ترافاريت_أساس_فروم_بايتات": "trafaret.base.FromBytes",
    "ترافاريت_أساس_فروم_بايتات_تشيك_اند_ريتورن": "trafaret.base.FromBytes.check_and_return",
    "ترافاريت_أساس_فوروارد": "trafaret.base.Forward",
    "ترافاريت_أساس_فوروارد_بروفيد": "trafaret.base.Forward.provide",
    "ترافاريت_أساس_فوروارد_ترانسفورم": "trafaret.base.Forward.transform",
    "ترافاريت_أساس_قائمة": "trafaret.base.List",
    "ترافاريت_أساس_قائمة_تشيك_كومون": "trafaret.base.List.check_common",
    "ترافاريت_أساس_قاموس": "trafaret.base.Dict",
    "ترافاريت_أساس_قاموس_الو_يكسترا": "trafaret.base.Dict.allow_extra",
    "ترافاريت_أساس_قاموس_ترانسفورم": "trafaret.base.Dict.transform",
    "ترافاريت_أساس_قاموس_مفاتيح": "trafaret.base.DictKeys",
    "ترافاريت_أساس_قاموس_ميرج": "trafaret.base.Dict.merge",
    "ترافاريت_أساس_قاموس_يجنور_يكسترا": "trafaret.base.Dict.ignore_extra",
    "ترافاريت_أساس_كاتش": "trafaret.base.catch",
    "ترافاريت_أساس_كالابل": "trafaret.base.Callable",
    "ترافاريت_أساس_كالابل_تشيك_قيمة": "trafaret.base.Callable.check_value",
    "ترافاريت_أساس_مابينج": "trafaret.base.Mapping",
    "ترافاريت_أساس_مابينج_ترانسفورم": "trafaret.base.Mapping.transform",
    "ترافاريت_أساس_مفتاح": "trafaret.base.Key",
    "ترافاريت_أساس_مفتاح_جلب_اسم": "trafaret.base.Key.get_name",
    "ترافاريت_أساس_مفتاح_جلب_بيانات": "trafaret.base.Key.get_data",
    "ترافاريت_أساس_مفتاح_ضبط_ترافاريت": "trafaret.base.Key.set_trafaret",
    "ترافاريت_أساس_منطقي": "trafaret.base.Bool",
    "ترافاريت_أساس_منطقي_تشيك_قيمة": "trafaret.base.Bool.check_value",
    "ترافاريت_أساس_نص": "trafaret.base.String",
    "ترافاريت_أساس_نص_تشيك_اند_ريتورن": "trafaret.base.String.check_and_return",
    "ترافاريت_أساس_نوع": "trafaret.base.Type",
    "ترافاريت_أساس_نوع_تيبينج_تشيكير": "trafaret.base.Type.typing_checker",
    "ترافاريت_أساس_نوع_ميتا": "trafaret.base.TypeMeta",
    "ترافاريت_أساس_نول": "trafaret.base.Null",
    "ترافاريت_أساس_نول_تشيك_قيمة": "trafaret.base.Null.check_value",
    "ترافاريت_أساس_ويث_ريبر": "trafaret.base.WithRepr",
    "ترافاريت_أساس_ويث_ريبر_ترانسفورم": "trafaret.base.WithRepr.transform",
    "ترافاريت_أساس_يجنور": "trafaret.base.ignore",
    "ترافاريت_أساس_يكستراكت_خطأ": "trafaret.base.extract_error",
    "ترافاريت_أساس_ينسور_ترافاريت": "trafaret.base.ensure_trafaret",
    "ترافاريت_أساس_ينوم": "trafaret.base.Enum",
    "ترافاريت_أساس_ينوم_تشيك_قيمة": "trafaret.base.Enum.check_value",
    "ترافاريت_اسينك_ميكسينس_استدعاء_اسينك_ميكسين": "trafaret.async_mixins.CallAsyncMixin",
    "ترافاريت_اسينك_ميكسينس_استدعاء_اسينك_ميكسين_اسينك_ترانسفورم": "trafaret.async_mixins.CallAsyncMixin.async_transform",
    "ترافاريت_اسينك_ميكسينس_اند_اسينك_ميكسين": "trafaret.async_mixins.AndAsyncMixin",
    "ترافاريت_اسينك_ميكسينس_اند_اسينك_ميكسين_اسينك_ترانسفورم": "trafaret.async_mixins.AndAsyncMixin.async_transform",
    "ترافاريت_اسينك_ميكسينس_ترافاريت_اسينك_ميكسين": "trafaret.async_mixins.TrafaretAsyncMixin",
    "ترافاريت_اسينك_ميكسينس_ترافاريت_اسينك_ميكسين_اسينك_تشيك": "trafaret.async_mixins.TrafaretAsyncMixin.async_check",
    "ترافاريت_اسينك_ميكسينس_صف_اسينك_ميكسين": "trafaret.async_mixins.TupleAsyncMixin",
    "ترافاريت_اسينك_ميكسينس_صف_اسينك_ميكسين_اسينك_ترانسفورم": "trafaret.async_mixins.TupleAsyncMixin.async_transform",
    "ترافاريت_اسينك_ميكسينس_فوروارد_اسينك_ميكسين": "trafaret.async_mixins.ForwardAsyncMixin",
    "ترافاريت_اسينك_ميكسينس_فوروارد_اسينك_ميكسين_اسينك_ترانسفورم": "trafaret.async_mixins.ForwardAsyncMixin.async_transform",
    "ترافاريت_اسينك_ميكسينس_قائمة_اسينك_ميكسين": "trafaret.async_mixins.ListAsyncMixin",
    "ترافاريت_اسينك_ميكسينس_قائمة_اسينك_ميكسين_اسينك_ترانسفورم": "trafaret.async_mixins.ListAsyncMixin.async_transform",
    "ترافاريت_اسينك_ميكسينس_قاموس_اسينك_ميكسين": "trafaret.async_mixins.DictAsyncMixin",
    "ترافاريت_اسينك_ميكسينس_قاموس_اسينك_ميكسين_اسينك_ترانسفورم": "trafaret.async_mixins.DictAsyncMixin.async_transform",
    "ترافاريت_اسينك_ميكسينس_مابينج_اسينك_ميكسين": "trafaret.async_mixins.MappingAsyncMixin",
    "ترافاريت_اسينك_ميكسينس_مابينج_اسينك_ميكسين_اسينك_ترانسفورم": "trafaret.async_mixins.MappingAsyncMixin.async_transform",
    "ترافاريت_اسينك_ميكسينس_مفتاح_اسينك_ميكسين": "trafaret.async_mixins.KeyAsyncMixin",
    "ترافاريت_اسينك_ميكسينس_مفتاح_اسينك_ميكسين_اسينك_استدعاء": "trafaret.async_mixins.KeyAsyncMixin.async_call",
    "ترافاريت_اسينك_ميكسينس_ور_اسينك_ميكسين": "trafaret.async_mixins.OrAsyncMixin",
    "ترافاريت_اسينك_ميكسينس_ور_اسينك_ميكسين_اسينك_ترانسفورم": "trafaret.async_mixins.OrAsyncMixin.async_transform",
    "ترافاريت_داتايرور_بيانات_خطأ": "trafaret.dataerror.DataError",
    "ترافاريت_داتايرور_بيانات_خطأ_إلى_ستروكت": "trafaret.dataerror.DataError.to_struct",
    "ترافاريت_داتايرور_بيانات_خطأ_اس_قاموس": "trafaret.dataerror.DataError.as_dict",
    "ترافاريت_ريجيكسب_ريجيكسب": "trafaret.regexp.Regexp",
    "ترافاريت_ريجيكسب_ريجيكسب_تشيك_اند_ريتورن": "trafaret.regexp.Regexp.check_and_return",
    "ترافاريت_ريجيكسب_ريجيكسب_راو": "trafaret.regexp.RegexpRaw",
    "ترافاريت_ريجيكسب_ريجيكسب_راو_تشيك_اند_ريتورن": "trafaret.regexp.RegexpRaw.check_and_return",
    "ترافاريت_ريجيكسب_ريجيكسب_نص": "trafaret.regexp.RegexpString",
    "ترافاريت_ريجيكسب_ريجيكسب_نص_تشيك_اند_ريتورن": "trafaret.regexp.RegexpString.check_and_return",
    "ترافاريت_كونتريب_رفك_3339_تاريخ": "trafaret.contrib.rfc_3339.Date",
    "ترافاريت_كونتريب_رفك_3339_تاريخ_تشيك_اند_ريتورن": "trafaret.contrib.rfc_3339.Date.check_and_return",
    "ترافاريت_كونتريب_رفك_3339_تاريخ_ووقت": "trafaret.contrib.rfc_3339.DateTime",
    "ترافاريت_كونتريب_رفك_3339_تاريخ_ووقت_تشيك_اند_ريتورن": "trafaret.contrib.rfc_3339.DateTime.check_and_return",
    "ترافاريت_كونتريب_وبجيكت_يد_مونجو_يد": "trafaret.contrib.object_id.MongoId",
    "ترافاريت_كونتريب_وبجيكت_يد_مونجو_يد_تشيك_اند_ريتورن": "trafaret.contrib.object_id.MongoId.check_and_return",
    "ترافاريت_كونستروكتور_كونستروكت": "trafaret.constructor.construct",
    "ترافاريت_كونستروكتور_كونستروكت_مفتاح": "trafaret.constructor.construct_key",
    "ترافاريت_كونستروكتور_كونستروكت_ميتا": "trafaret.constructor.ConstructMeta",
    "ترافاريت_ليب_بي_3_ميتافيكس": "trafaret.lib.py3metafix",
    "ترافاريت_ليب_جلب_كالابل_ارجس": "trafaret.lib.get_callable_args",
    "ترافاريت_ليب_ويث_كونتيكست_كالير": "trafaret.lib.WithContextCaller",
    "ترافاريت_ليب_ويث_كونتيكست_كالير_2": "trafaret.lib.with_context_caller",
    "ترافاريت_ليب_ويثاوت_كونتيكست_كالير": "trafaret.lib.WithoutContextCaller",
    "ترافاريت_مفاتيح_سوبديكت": "trafaret.keys.subdict",
    "ترافاريت_مفاتيح_كسور_مفتاح": "trafaret.keys.xor_key",
    "ترافاريت_مفاتيح_كونفيرم_مفتاح": "trafaret.keys.confirm_key",
    "ترافاريت_مفاتيح_مفاتيح_سوبسيت": "trafaret.keys.KeysSubset",
    "ترافاريت_نوميريك_إلى_ديسيمال": "trafaret.numeric.ToDecimal",
    "ترافاريت_نوميريك_إلى_ديسيمال_تشيك_اند_ريتورن": "trafaret.numeric.ToDecimal.check_and_return",
    "ترافاريت_نوميريك_إلى_صحيح": "trafaret.numeric.ToInt",
    "ترافاريت_نوميريك_إلى_صحيح_تشيك_اند_ريتورن": "trafaret.numeric.ToInt.check_and_return",
    "ترافاريت_نوميريك_إلى_عشري": "trafaret.numeric.ToFloat",
    "ترافاريت_نوميريك_إلى_عشري_تشيك_اند_ريتورن": "trafaret.numeric.ToFloat.check_and_return",
    "ترافاريت_نوميريك_رقم_ميتا": "trafaret.numeric.NumberMeta",
    "ترافاريت_نوميريك_صحيح": "trafaret.numeric.Int",
    "ترافاريت_وتيلس_ريكورسيف_ونفولد": "trafaret.utils.recursive_unfold",
    "ترافاريت_وتيلس_فولد": "trafaret.utils.fold",
    "ترافاريت_وتيلس_قسّم": "trafaret.utils.split",
    "ترافاريت_وتيلس_ونفولد": "trafaret.utils.unfold",
    "ترافاريت_ينتيرنيت_URL_ساف": "trafaret.internet.URLSafe",
    "ترافاريت_ينتيرنيت_ديكود_ورل_يدنا": "trafaret.internet.decode_url_idna",
    "ترافاريت_ينتيرنيت_هيكس": "trafaret.internet.Hex",
    "ترافاريت_ينتيرنيت_يميل_يدنا_ينكود": "trafaret.internet.email_idna_encode",
}

TRAFARET_CONSTS = {
    "ترافاريت_أساس_بايتات_TYPE_ERROR_CODE": "trafaret.base.Bytes.TYPE_ERROR_CODE",
    "ترافاريت_أساس_بايتات_TYPE_ERROR_ميساج": "trafaret.base.Bytes.TYPE_ERROR_MESSAGE",
    "ترافاريت_أساس_نص_TYPE_ERROR_CODE": "trafaret.base.String.TYPE_ERROR_CODE",
    "ترافاريت_أساس_نص_TYPE_ERROR_ميساج": "trafaret.base.String.TYPE_ERROR_MESSAGE",
    "ترافاريت_كوديس_DOES_NOT_MATCH_ANY": "trafaret.codes.DOES_NOT_MATCH_ANY",
    "ترافاريت_كوديس_DOES_NOT_MATCH_RE": "trafaret.codes.DOES_NOT_MATCH_RE",
    "ترافاريت_كوديس_DOES_NOT_MATCH_فورمات": "trafaret.codes.DOES_NOT_MATCH_FORMAT",
    "ترافاريت_كوديس_EMPTY_نص": "trafaret.codes.EMPTY_STRING",
    "ترافاريت_كوديس_IS_NOT_A_BYTES_نص": "trafaret.codes.IS_NOT_A_BYTES_STRING",
    "ترافاريت_كوديس_IS_NOT_A_DICT": "trafaret.codes.IS_NOT_A_DICT",
    "ترافاريت_كوديس_IS_NOT_A_LIST": "trafaret.codes.IS_NOT_A_LIST",
    "ترافاريت_كوديس_IS_NOT_A_رقم": "trafaret.codes.IS_NOT_A_NUMBER",
    "ترافاريت_كوديس_IS_NOT_A_نص": "trafaret.codes.IS_NOT_A_STRING",
    "ترافاريت_كوديس_IS_NOT_BOOL": "trafaret.codes.IS_NOT_BOOL",
    "ترافاريت_كوديس_IS_NOT_BYTES": "trafaret.codes.IS_NOT_BYTES",
    "ترافاريت_كوديس_IS_NOT_INT": "trafaret.codes.IS_NOT_INT",
    "ترافاريت_كوديس_IS_NOT_IP": "trafaret.codes.IS_NOT_IP",
    "ترافاريت_كوديس_IS_NOT_NULL": "trafaret.codes.IS_NOT_NULL",
    "ترافاريت_كوديس_IS_NOT_VALID_EMAIL": "trafaret.codes.IS_NOT_VALID_EMAIL",
    "ترافاريت_كوديس_IS_NOT_VALID_URL": "trafaret.codes.IS_NOT_VALID_URL",
    "ترافاريت_كوديس_IS_NOT_بالضبط": "trafaret.codes.IS_NOT_EXACTLY",
    "ترافاريت_كوديس_IS_NOT_كالابل": "trafaret.codes.IS_NOT_CALLABLE",
    "ترافاريت_كوديس_IS_NOT_كونفيرتيبل_TO_BOOL": "trafaret.codes.IS_NOT_CONVERTIBLE_TO_BOOL",
    "ترافاريت_كوديس_IS_NOT_كونفيرتيبل_TO_DATE": "trafaret.codes.IS_NOT_CONVERTIBLE_TO_DATE",
    "ترافاريت_كوديس_IS_NOT_كونفيرتيبل_TO_تاريخ_ووقت": "trafaret.codes.IS_NOT_CONVERTIBLE_TO_DATETIME",
    "ترافاريت_كوديس_LONG_نص": "trafaret.codes.LONG_STRING",
    "ترافاريت_كوديس_LOT_يليمينتس": "trafaret.codes.LOT_ELEMENTS",
    "ترافاريت_كوديس_MUST_BE_EQUAL": "trafaret.codes.MUST_BE_EQUAL",
    "ترافاريت_كوديس_NOT_DATE": "trafaret.codes.NOT_DATE",
    "ترافاريت_كوديس_NOT_الويد": "trafaret.codes.NOT_ALLOWED",
    "ترافاريت_كوديس_NOT_تاريخ_ووقت": "trafaret.codes.NOT_DATETIME",
    "ترافاريت_كوديس_ONE_IS_ريكويريد": "trafaret.codes.ONE_IS_REQUIRED",
    "ترافاريت_كوديس_ONLY_ONE_MUST_BE_ديفينيد": "trafaret.codes.ONLY_ONE_MUST_BE_DEFINED",
    "ترافاريت_كوديس_PAIR_ميمبيرس_DID_NOT_MATCH": "trafaret.codes.PAIR_MEMBERS_DID_NOT_MATCH",
    "ترافاريت_كوديس_SHORT_نص": "trafaret.codes.SHORT_STRING",
    "ترافاريت_كوديس_SOME_يليمينتس_DID_NOT_MATCH": "trafaret.codes.SOME_ELEMENTS_DID_NOT_MATCH",
    "ترافاريت_كوديس_TOO_BIG": "trafaret.codes.TOO_BIG",
    "ترافاريت_كوديس_TOO_LONG": "trafaret.codes.TOO_LONG",
    "ترافاريت_كوديس_TOO_SHORT": "trafaret.codes.TOO_SHORT",
    "ترافاريت_كوديس_TOO_SMALL": "trafaret.codes.TOO_SMALL",
    "ترافاريت_كوديس_TUPLE_LIKE": "trafaret.codes.TUPLE_LIKE",
    "ترافاريت_كوديس_WRONG_TYPE": "trafaret.codes.WRONG_TYPE",
    "ترافاريت_كوديس_ترافاريت_IS_NOT_SET": "trafaret.codes.TRAFARET_IS_NOT_SET",
    "ترافاريت_كوديس_ريكويريد": "trafaret.codes.REQUIRED",
    "ترافاريت_كوديس_شادويد": "trafaret.codes.SHADOWED",
    "ترافاريت_كوديس_كانوت_BE_ديكوديد": "trafaret.codes.CANNOT_BE_DECODED",
    "ترافاريت_كوديس_كانوت_BE_ينكوديد": "trafaret.codes.CANNOT_BE_ENCODED",
    "ترافاريت_كوديس_مابينج_فيليد": "trafaret.codes.MAPPING_FAILED",
    "ترافاريت_كوديس_نوثينج_MATCH": "trafaret.codes.NOTHING_MATCH",
    "ترافاريت_كوديس_ينفاليد_ديسيمال": "trafaret.codes.INVALID_DECIMAL",
    "ترافاريت_ينتيرنيت_MAX_EMAIL_LEN": "trafaret.internet.MAX_EMAIL_LEN",
}

IMPORT_MODULES = ['trafaret', 'trafaret.async_mixins', 'trafaret.base', 'trafaret.codes', 'trafaret.constructor', 'trafaret.contrib.object_id', 'trafaret.contrib.rfc_3339', 'trafaret.dataerror', 'trafaret.internet', 'trafaret.keys', 'trafaret.lib', 'trafaret.numeric', 'trafaret.regexp', 'trafaret.utils']
IMPORT_CHECK = r"(?<![\w.])(?:trafaret)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRAFARET_HELP = [
    "# trafaret - مكتبة trafaret للغة APL",
]

_TRAFARET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trafaret_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRAFARET_CONSTS:
        return TRAFARET_CONSTS[word]
    if word in TRAFARET_FUNCS:
        return TRAFARET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRAFARET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRAFARET_TOKEN.sub(_trafaret_replace, text)
