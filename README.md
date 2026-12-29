Last updated: 2026-12-04

# مكتبة trafaret للغة APL

مكتبة trafaret للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `trafaret`.

## التثبيت

```
عمار مكتبة تحميل trafaret
```

أو من داخل مشروعك:

```apl
استورد trafaret
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `trafaret`، فلازم تكون متسطبة:

```
pip install trafaret
```

## الكلمات اللي بتضيفها

**186 عنصراً عربياً** (الدوال: 135، الثوابت: 51).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ترافاريت_أساس_أي` | `trafaret.base.Any` | دالة |
| `ترافاريت_أساس_أي_تشيك_قيمة` | `trafaret.base.Any.check_value` | دالة |
| `ترافاريت_أساس_أي_نص` | `trafaret.base.AnyString` | دالة |
| `ترافاريت_أساس_إلى_بايتات` | `trafaret.base.ToBytes` | دالة |
| `ترافاريت_أساس_إلى_بايتات_تشيك_اند_ريتورن` | `trafaret.base.ToBytes.check_and_return` | دالة |
| `ترافاريت_أساس_إلى_تاريخ` | `trafaret.base.ToDate` | دالة |
| `ترافاريت_أساس_إلى_تاريخ_تشيك_اند_ريتورن` | `trafaret.base.ToDate.check_and_return` | دالة |
| `ترافاريت_أساس_إلى_تاريخ_وقت` | `trafaret.base.ToDateTime` | دالة |
| `ترافاريت_أساس_إلى_تاريخ_وقت_تشيك_اند_ريتورن` | `trafaret.base.ToDateTime.check_and_return` | دالة |
| `ترافاريت_أساس_إلى_منطقي` | `trafaret.base.ToBool` | دالة |
| `ترافاريت_أساس_إلى_منطقي_تشيك_اند_ريتورن` | `trafaret.base.ToBool.check_and_return` | دالة |
| `ترافاريت_أساس_اتوم` | `trafaret.base.Atom` | دالة |
| `ترافاريت_أساس_اتوم_تشيك_قيمة` | `trafaret.base.Atom.check_value` | دالة |
| `ترافاريت_أساس_استدعاء` | `trafaret.base.Call` | دالة |
| `ترافاريت_أساس_استدعاء_ترانسفورم` | `trafaret.base.Call.transform` | دالة |
| `ترافاريت_أساس_اند` | `trafaret.base.And` | دالة |
| `ترافاريت_أساس_اند_ترانسفورم` | `trafaret.base.And.transform` | دالة |
| `ترافاريت_أساس_بايتات` | `trafaret.base.Bytes` | دالة |
| `ترافاريت_أساس_تاريخ` | `trafaret.base.Date` | دالة |
| `ترافاريت_أساس_تاريخ_تشيك_اند_ريتورن` | `trafaret.base.Date.check_and_return` | دالة |
| `ترافاريت_أساس_تاريخ_ووقت` | `trafaret.base.DateTime` | دالة |
| `ترافاريت_أساس_تاريخ_ووقت_تشيك_اند_ريتورن` | `trafaret.base.DateTime.check_and_return` | دالة |
| `ترافاريت_أساس_ترافاريت_ميتا` | `trafaret.base.TrafaretMeta` | دالة |
| `ترافاريت_أساس_جوارد` | `trafaret.base.guard` | دالة |
| `ترافاريت_أساس_جوارد_خطأ` | `trafaret.base.GuardError` | دالة |
| `ترافاريت_أساس_ديبريكاتيد` | `trafaret.base.deprecated` | دالة |
| `ترافاريت_أساس_سكوار_براكيتس_ميتا` | `trafaret.base.SquareBracketsMeta` | دالة |
| `ترافاريت_أساس_سوبكلاس` | `trafaret.base.Subclass` | دالة |
| `ترافاريت_أساس_سوبكلاس_تيبينج_تشيكير` | `trafaret.base.Subclass.typing_checker` | دالة |
| `ترافاريت_أساس_صف` | `trafaret.base.Tuple` | دالة |
| `ترافاريت_أساس_صف_ترانسفورم` | `trafaret.base.Tuple.transform` | دالة |
| `ترافاريت_أساس_صف_تشيك_كومون` | `trafaret.base.Tuple.check_common` | دالة |
| `ترافاريت_أساس_عند_خطأ` | `trafaret.base.OnError` | دالة |
| `ترافاريت_أساس_عند_خطأ_ترانسفورم` | `trafaret.base.OnError.transform` | دالة |
| `ترافاريت_أساس_فروم_بايتات` | `trafaret.base.FromBytes` | دالة |
| `ترافاريت_أساس_فروم_بايتات_تشيك_اند_ريتورن` | `trafaret.base.FromBytes.check_and_return` | دالة |
| `ترافاريت_أساس_فوروارد` | `trafaret.base.Forward` | دالة |
| `ترافاريت_أساس_فوروارد_بروفيد` | `trafaret.base.Forward.provide` | دالة |
| `ترافاريت_أساس_فوروارد_ترانسفورم` | `trafaret.base.Forward.transform` | دالة |
| `ترافاريت_أساس_قائمة` | `trafaret.base.List` | دالة |
| `ترافاريت_أساس_قائمة_تشيك_كومون` | `trafaret.base.List.check_common` | دالة |
| `ترافاريت_أساس_قاموس` | `trafaret.base.Dict` | دالة |
| `ترافاريت_أساس_قاموس_الو_يكسترا` | `trafaret.base.Dict.allow_extra` | دالة |
| `ترافاريت_أساس_قاموس_ترانسفورم` | `trafaret.base.Dict.transform` | دالة |
| `ترافاريت_أساس_قاموس_مفاتيح` | `trafaret.base.DictKeys` | دالة |
| `ترافاريت_أساس_قاموس_ميرج` | `trafaret.base.Dict.merge` | دالة |
| `ترافاريت_أساس_قاموس_يجنور_يكسترا` | `trafaret.base.Dict.ignore_extra` | دالة |
| `ترافاريت_أساس_كاتش` | `trafaret.base.catch` | دالة |
| `ترافاريت_أساس_كالابل` | `trafaret.base.Callable` | دالة |
| `ترافاريت_أساس_كالابل_تشيك_قيمة` | `trafaret.base.Callable.check_value` | دالة |
| `ترافاريت_أساس_مابينج` | `trafaret.base.Mapping` | دالة |
| `ترافاريت_أساس_مابينج_ترانسفورم` | `trafaret.base.Mapping.transform` | دالة |
| `ترافاريت_أساس_مفتاح` | `trafaret.base.Key` | دالة |
| `ترافاريت_أساس_مفتاح_جلب_اسم` | `trafaret.base.Key.get_name` | دالة |
| `ترافاريت_أساس_مفتاح_جلب_بيانات` | `trafaret.base.Key.get_data` | دالة |
| `ترافاريت_أساس_مفتاح_ضبط_ترافاريت` | `trafaret.base.Key.set_trafaret` | دالة |
| `ترافاريت_أساس_منطقي` | `trafaret.base.Bool` | دالة |
| `ترافاريت_أساس_منطقي_تشيك_قيمة` | `trafaret.base.Bool.check_value` | دالة |
| `ترافاريت_أساس_نص` | `trafaret.base.String` | دالة |
| `ترافاريت_أساس_نص_تشيك_اند_ريتورن` | `trafaret.base.String.check_and_return` | دالة |
| `ترافاريت_أساس_نوع` | `trafaret.base.Type` | دالة |
| `ترافاريت_أساس_نوع_تيبينج_تشيكير` | `trafaret.base.Type.typing_checker` | دالة |
| `ترافاريت_أساس_نوع_ميتا` | `trafaret.base.TypeMeta` | دالة |
| `ترافاريت_أساس_نول` | `trafaret.base.Null` | دالة |
| `ترافاريت_أساس_نول_تشيك_قيمة` | `trafaret.base.Null.check_value` | دالة |
| `ترافاريت_أساس_ويث_ريبر` | `trafaret.base.WithRepr` | دالة |
| `ترافاريت_أساس_ويث_ريبر_ترانسفورم` | `trafaret.base.WithRepr.transform` | دالة |
| `ترافاريت_أساس_يجنور` | `trafaret.base.ignore` | دالة |
| `ترافاريت_أساس_يكستراكت_خطأ` | `trafaret.base.extract_error` | دالة |
| `ترافاريت_أساس_ينسور_ترافاريت` | `trafaret.base.ensure_trafaret` | دالة |
| `ترافاريت_أساس_ينوم` | `trafaret.base.Enum` | دالة |
| `ترافاريت_أساس_ينوم_تشيك_قيمة` | `trafaret.base.Enum.check_value` | دالة |
| `ترافاريت_اسينك_ميكسينس_استدعاء_اسينك_ميكسين` | `trafaret.async_mixins.CallAsyncMixin` | دالة |
| `ترافاريت_اسينك_ميكسينس_استدعاء_اسينك_ميكسين_اسينك_ترانسفورم` | `trafaret.async_mixins.CallAsyncMixin.async_transform` | دالة |
| `ترافاريت_اسينك_ميكسينس_اند_اسينك_ميكسين` | `trafaret.async_mixins.AndAsyncMixin` | دالة |
| `ترافاريت_اسينك_ميكسينس_اند_اسينك_ميكسين_اسينك_ترانسفورم` | `trafaret.async_mixins.AndAsyncMixin.async_transform` | دالة |
| `ترافاريت_اسينك_ميكسينس_ترافاريت_اسينك_ميكسين` | `trafaret.async_mixins.TrafaretAsyncMixin` | دالة |
| `ترافاريت_اسينك_ميكسينس_ترافاريت_اسينك_ميكسين_اسينك_تشيك` | `trafaret.async_mixins.TrafaretAsyncMixin.async_check` | دالة |
| `ترافاريت_اسينك_ميكسينس_صف_اسينك_ميكسين` | `trafaret.async_mixins.TupleAsyncMixin` | دالة |
| `ترافاريت_اسينك_ميكسينس_صف_اسينك_ميكسين_اسينك_ترانسفورم` | `trafaret.async_mixins.TupleAsyncMixin.async_transform` | دالة |
| `ترافاريت_اسينك_ميكسينس_فوروارد_اسينك_ميكسين` | `trafaret.async_mixins.ForwardAsyncMixin` | دالة |
| `ترافاريت_اسينك_ميكسينس_فوروارد_اسينك_ميكسين_اسينك_ترانسفورم` | `trafaret.async_mixins.ForwardAsyncMixin.async_transform` | دالة |
| `ترافاريت_اسينك_ميكسينس_قائمة_اسينك_ميكسين` | `trafaret.async_mixins.ListAsyncMixin` | دالة |
| `ترافاريت_اسينك_ميكسينس_قائمة_اسينك_ميكسين_اسينك_ترانسفورم` | `trafaret.async_mixins.ListAsyncMixin.async_transform` | دالة |
| `ترافاريت_اسينك_ميكسينس_قاموس_اسينك_ميكسين` | `trafaret.async_mixins.DictAsyncMixin` | دالة |
| `ترافاريت_اسينك_ميكسينس_قاموس_اسينك_ميكسين_اسينك_ترانسفورم` | `trafaret.async_mixins.DictAsyncMixin.async_transform` | دالة |
| `ترافاريت_اسينك_ميكسينس_مابينج_اسينك_ميكسين` | `trafaret.async_mixins.MappingAsyncMixin` | دالة |
| `ترافاريت_اسينك_ميكسينس_مابينج_اسينك_ميكسين_اسينك_ترانسفورم` | `trafaret.async_mixins.MappingAsyncMixin.async_transform` | دالة |
| `ترافاريت_اسينك_ميكسينس_مفتاح_اسينك_ميكسين` | `trafaret.async_mixins.KeyAsyncMixin` | دالة |
| `ترافاريت_اسينك_ميكسينس_مفتاح_اسينك_ميكسين_اسينك_استدعاء` | `trafaret.async_mixins.KeyAsyncMixin.async_call` | دالة |
| `ترافاريت_اسينك_ميكسينس_ور_اسينك_ميكسين` | `trafaret.async_mixins.OrAsyncMixin` | دالة |
| `ترافاريت_اسينك_ميكسينس_ور_اسينك_ميكسين_اسينك_ترانسفورم` | `trafaret.async_mixins.OrAsyncMixin.async_transform` | دالة |
| `ترافاريت_داتايرور_بيانات_خطأ` | `trafaret.dataerror.DataError` | دالة |
| `ترافاريت_داتايرور_بيانات_خطأ_إلى_ستروكت` | `trafaret.dataerror.DataError.to_struct` | دالة |
| `ترافاريت_داتايرور_بيانات_خطأ_اس_قاموس` | `trafaret.dataerror.DataError.as_dict` | دالة |
| `ترافاريت_ريجيكسب_ريجيكسب` | `trafaret.regexp.Regexp` | دالة |
| `ترافاريت_ريجيكسب_ريجيكسب_تشيك_اند_ريتورن` | `trafaret.regexp.Regexp.check_and_return` | دالة |
| `ترافاريت_ريجيكسب_ريجيكسب_راو` | `trafaret.regexp.RegexpRaw` | دالة |
| `ترافاريت_ريجيكسب_ريجيكسب_راو_تشيك_اند_ريتورن` | `trafaret.regexp.RegexpRaw.check_and_return` | دالة |
| `ترافاريت_ريجيكسب_ريجيكسب_نص` | `trafaret.regexp.RegexpString` | دالة |
| `ترافاريت_ريجيكسب_ريجيكسب_نص_تشيك_اند_ريتورن` | `trafaret.regexp.RegexpString.check_and_return` | دالة |
| `ترافاريت_كونتريب_رفك_3339_تاريخ` | `trafaret.contrib.rfc_3339.Date` | دالة |
| `ترافاريت_كونتريب_رفك_3339_تاريخ_تشيك_اند_ريتورن` | `trafaret.contrib.rfc_3339.Date.check_and_return` | دالة |
| `ترافاريت_كونتريب_رفك_3339_تاريخ_ووقت` | `trafaret.contrib.rfc_3339.DateTime` | دالة |
| `ترافاريت_كونتريب_رفك_3339_تاريخ_ووقت_تشيك_اند_ريتورن` | `trafaret.contrib.rfc_3339.DateTime.check_and_return` | دالة |
| `ترافاريت_كونتريب_وبجيكت_يد_مونجو_يد` | `trafaret.contrib.object_id.MongoId` | دالة |
| `ترافاريت_كونتريب_وبجيكت_يد_مونجو_يد_تشيك_اند_ريتورن` | `trafaret.contrib.object_id.MongoId.check_and_return` | دالة |
| `ترافاريت_كونستروكتور_كونستروكت` | `trafaret.constructor.construct` | دالة |
| `ترافاريت_كونستروكتور_كونستروكت_مفتاح` | `trafaret.constructor.construct_key` | دالة |
| `ترافاريت_كونستروكتور_كونستروكت_ميتا` | `trafaret.constructor.ConstructMeta` | دالة |
| `ترافاريت_ليب_بي_3_ميتافيكس` | `trafaret.lib.py3metafix` | دالة |
| `ترافاريت_ليب_جلب_كالابل_ارجس` | `trafaret.lib.get_callable_args` | دالة |
| `ترافاريت_ليب_ويث_كونتيكست_كالير` | `trafaret.lib.WithContextCaller` | دالة |
| `ترافاريت_ليب_ويث_كونتيكست_كالير_2` | `trafaret.lib.with_context_caller` | دالة |
| `ترافاريت_ليب_ويثاوت_كونتيكست_كالير` | `trafaret.lib.WithoutContextCaller` | دالة |
| `ترافاريت_مفاتيح_سوبديكت` | `trafaret.keys.subdict` | دالة |
| `ترافاريت_مفاتيح_كسور_مفتاح` | `trafaret.keys.xor_key` | دالة |
| `ترافاريت_مفاتيح_كونفيرم_مفتاح` | `trafaret.keys.confirm_key` | دالة |
| `ترافاريت_مفاتيح_مفاتيح_سوبسيت` | `trafaret.keys.KeysSubset` | دالة |
| `ترافاريت_نوميريك_إلى_ديسيمال` | `trafaret.numeric.ToDecimal` | دالة |
| `ترافاريت_نوميريك_إلى_ديسيمال_تشيك_اند_ريتورن` | `trafaret.numeric.ToDecimal.check_and_return` | دالة |
| `ترافاريت_نوميريك_إلى_صحيح` | `trafaret.numeric.ToInt` | دالة |
| `ترافاريت_نوميريك_إلى_صحيح_تشيك_اند_ريتورن` | `trafaret.numeric.ToInt.check_and_return` | دالة |
| `ترافاريت_نوميريك_إلى_عشري` | `trafaret.numeric.ToFloat` | دالة |
| `ترافاريت_نوميريك_إلى_عشري_تشيك_اند_ريتورن` | `trafaret.numeric.ToFloat.check_and_return` | دالة |
| `ترافاريت_نوميريك_رقم_ميتا` | `trafaret.numeric.NumberMeta` | دالة |
| `ترافاريت_نوميريك_صحيح` | `trafaret.numeric.Int` | دالة |
| `ترافاريت_وتيلس_ريكورسيف_ونفولد` | `trafaret.utils.recursive_unfold` | دالة |
| `ترافاريت_وتيلس_فولد` | `trafaret.utils.fold` | دالة |
| `ترافاريت_وتيلس_قسّم` | `trafaret.utils.split` | دالة |
| `ترافاريت_وتيلس_ونفولد` | `trafaret.utils.unfold` | دالة |
| `ترافاريت_ينتيرنيت_URL_ساف` | `trafaret.internet.URLSafe` | دالة |
| `ترافاريت_ينتيرنيت_ديكود_ورل_يدنا` | `trafaret.internet.decode_url_idna` | دالة |
| `ترافاريت_ينتيرنيت_هيكس` | `trafaret.internet.Hex` | دالة |
| `ترافاريت_ينتيرنيت_يميل_يدنا_ينكود` | `trafaret.internet.email_idna_encode` | دالة |
| `ترافاريت_أساس_بايتات_TYPE_ERROR_CODE` | `trafaret.base.Bytes.TYPE_ERROR_CODE` | ثابت |
| `ترافاريت_أساس_بايتات_TYPE_ERROR_ميساج` | `trafaret.base.Bytes.TYPE_ERROR_MESSAGE` | ثابت |
| `ترافاريت_أساس_نص_TYPE_ERROR_CODE` | `trafaret.base.String.TYPE_ERROR_CODE` | ثابت |
| `ترافاريت_أساس_نص_TYPE_ERROR_ميساج` | `trafaret.base.String.TYPE_ERROR_MESSAGE` | ثابت |
| `ترافاريت_كوديس_DOES_NOT_MATCH_ANY` | `trafaret.codes.DOES_NOT_MATCH_ANY` | ثابت |
| `ترافاريت_كوديس_DOES_NOT_MATCH_RE` | `trafaret.codes.DOES_NOT_MATCH_RE` | ثابت |
| `ترافاريت_كوديس_DOES_NOT_MATCH_فورمات` | `trafaret.codes.DOES_NOT_MATCH_FORMAT` | ثابت |
| `ترافاريت_كوديس_EMPTY_نص` | `trafaret.codes.EMPTY_STRING` | ثابت |
| `ترافاريت_كوديس_IS_NOT_A_BYTES_نص` | `trafaret.codes.IS_NOT_A_BYTES_STRING` | ثابت |
| `ترافاريت_كوديس_IS_NOT_A_DICT` | `trafaret.codes.IS_NOT_A_DICT` | ثابت |
| `ترافاريت_كوديس_IS_NOT_A_LIST` | `trafaret.codes.IS_NOT_A_LIST` | ثابت |
| `ترافاريت_كوديس_IS_NOT_A_رقم` | `trafaret.codes.IS_NOT_A_NUMBER` | ثابت |
| `ترافاريت_كوديس_IS_NOT_A_نص` | `trafaret.codes.IS_NOT_A_STRING` | ثابت |
| `ترافاريت_كوديس_IS_NOT_BOOL` | `trafaret.codes.IS_NOT_BOOL` | ثابت |
| `ترافاريت_كوديس_IS_NOT_BYTES` | `trafaret.codes.IS_NOT_BYTES` | ثابت |
| `ترافاريت_كوديس_IS_NOT_INT` | `trafaret.codes.IS_NOT_INT` | ثابت |
| `ترافاريت_كوديس_IS_NOT_IP` | `trafaret.codes.IS_NOT_IP` | ثابت |
| `ترافاريت_كوديس_IS_NOT_NULL` | `trafaret.codes.IS_NOT_NULL` | ثابت |
| `ترافاريت_كوديس_IS_NOT_VALID_EMAIL` | `trafaret.codes.IS_NOT_VALID_EMAIL` | ثابت |
| `ترافاريت_كوديس_IS_NOT_VALID_URL` | `trafaret.codes.IS_NOT_VALID_URL` | ثابت |
| `ترافاريت_كوديس_IS_NOT_بالضبط` | `trafaret.codes.IS_NOT_EXACTLY` | ثابت |
| `ترافاريت_كوديس_IS_NOT_كالابل` | `trafaret.codes.IS_NOT_CALLABLE` | ثابت |
| `ترافاريت_كوديس_IS_NOT_كونفيرتيبل_TO_BOOL` | `trafaret.codes.IS_NOT_CONVERTIBLE_TO_BOOL` | ثابت |
| `ترافاريت_كوديس_IS_NOT_كونفيرتيبل_TO_DATE` | `trafaret.codes.IS_NOT_CONVERTIBLE_TO_DATE` | ثابت |
| `ترافاريت_كوديس_IS_NOT_كونفيرتيبل_TO_تاريخ_ووقت` | `trafaret.codes.IS_NOT_CONVERTIBLE_TO_DATETIME` | ثابت |
| `ترافاريت_كوديس_LONG_نص` | `trafaret.codes.LONG_STRING` | ثابت |
| `ترافاريت_كوديس_LOT_يليمينتس` | `trafaret.codes.LOT_ELEMENTS` | ثابت |
| `ترافاريت_كوديس_MUST_BE_EQUAL` | `trafaret.codes.MUST_BE_EQUAL` | ثابت |
| `ترافاريت_كوديس_NOT_DATE` | `trafaret.codes.NOT_DATE` | ثابت |
| `ترافاريت_كوديس_NOT_الويد` | `trafaret.codes.NOT_ALLOWED` | ثابت |
| `ترافاريت_كوديس_NOT_تاريخ_ووقت` | `trafaret.codes.NOT_DATETIME` | ثابت |
| `ترافاريت_كوديس_ONE_IS_ريكويريد` | `trafaret.codes.ONE_IS_REQUIRED` | ثابت |
| `ترافاريت_كوديس_ONLY_ONE_MUST_BE_ديفينيد` | `trafaret.codes.ONLY_ONE_MUST_BE_DEFINED` | ثابت |
| `ترافاريت_كوديس_PAIR_ميمبيرس_DID_NOT_MATCH` | `trafaret.codes.PAIR_MEMBERS_DID_NOT_MATCH` | ثابت |
| `ترافاريت_كوديس_SHORT_نص` | `trafaret.codes.SHORT_STRING` | ثابت |
| `ترافاريت_كوديس_SOME_يليمينتس_DID_NOT_MATCH` | `trafaret.codes.SOME_ELEMENTS_DID_NOT_MATCH` | ثابت |
| `ترافاريت_كوديس_TOO_BIG` | `trafaret.codes.TOO_BIG` | ثابت |
| `ترافاريت_كوديس_TOO_LONG` | `trafaret.codes.TOO_LONG` | ثابت |
| `ترافاريت_كوديس_TOO_SHORT` | `trafaret.codes.TOO_SHORT` | ثابت |
| `ترافاريت_كوديس_TOO_SMALL` | `trafaret.codes.TOO_SMALL` | ثابت |
| `ترافاريت_كوديس_TUPLE_LIKE` | `trafaret.codes.TUPLE_LIKE` | ثابت |
| `ترافاريت_كوديس_WRONG_TYPE` | `trafaret.codes.WRONG_TYPE` | ثابت |
| `ترافاريت_كوديس_ترافاريت_IS_NOT_SET` | `trafaret.codes.TRAFARET_IS_NOT_SET` | ثابت |
| `ترافاريت_كوديس_ريكويريد` | `trafaret.codes.REQUIRED` | ثابت |
| `ترافاريت_كوديس_شادويد` | `trafaret.codes.SHADOWED` | ثابت |
| `ترافاريت_كوديس_كانوت_BE_ديكوديد` | `trafaret.codes.CANNOT_BE_DECODED` | ثابت |
| `ترافاريت_كوديس_كانوت_BE_ينكوديد` | `trafaret.codes.CANNOT_BE_ENCODED` | ثابت |
| `ترافاريت_كوديس_مابينج_فيليد` | `trafaret.codes.MAPPING_FAILED` | ثابت |
| `ترافاريت_كوديس_نوثينج_MATCH` | `trafaret.codes.NOTHING_MATCH` | ثابت |
| `ترافاريت_كوديس_ينفاليد_ديسيمال` | `trafaret.codes.INVALID_DECIMAL` | ثابت |
| `ترافاريت_ينتيرنيت_MAX_EMAIL_LEN` | `trafaret.internet.MAX_EMAIL_LEN` | ثابت |
