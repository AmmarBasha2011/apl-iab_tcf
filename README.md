Last updated: 2026-12-06

# مكتبة iab_tcf للغة APL

مكتبة iab_tcf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `iab_tcf`.

## التثبيت

```
عمار مكتبة تحميل iab_tcf
```

أو من داخل مشروعك:

```apl
استورد iab_tcf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `iab_tcf`، فلازم تكون متسطبة:

```
pip install iab-tcf
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 41، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ياب_تكف_بيتس_ريدير` | `iab_tcf.bits.Reader` | دالة |
| `ياب_تكف_بيتس_ريدير_اقرأ_بيتس` | `iab_tcf.bits.Reader.read_bits` | دالة |
| `ياب_تكف_بيتس_ريدير_اقرأ_بيتفيلد` | `iab_tcf.bits.Reader.read_bitfield` | دالة |
| `ياب_تكف_بيتس_ريدير_اقرأ_تشاراكتير` | `iab_tcf.bits.Reader.read_character` | دالة |
| `ياب_تكف_بيتس_ريدير_اقرأ_صحيح` | `iab_tcf.bits.Reader.read_int` | دالة |
| `ياب_تكف_بيتس_ريدير_اقرأ_مدى` | `iab_tcf.bits.Reader.read_range` | دالة |
| `ياب_تكف_بيتس_ريدير_اقرأ_منطقي` | `iab_tcf.bits.Reader.read_bool` | دالة |
| `ياب_تكف_بيتس_ريدير_اقرأ_نص` | `iab_tcf.bits.Reader.read_string` | دالة |
| `ياب_تكف_بيتس_ريدير_اقرأ_وقت` | `iab_tcf.bits.Reader.read_time` | دالة |
| `ياب_تكف_ديكود` | `iab_tcf.decode` | دالة |
| `ياب_تكف_ف_2_بوبليشير_تك_بوب_TC_ينتري` | `iab_tcf.v2.publisher_tc.PubTCEntry` | دالة |
| `ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري` | `iab_tcf.v2.publisher_restriction.PubRestrictionEntry` | دالة |
| `ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_هل_بوبليشير_ريستريكتيد` | `iab_tcf.v2.publisher_restriction.PubRestrictionEntry.is_publisher_restricted` | دالة |
| `ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_هل_كونسينت_ريكويريد` | `iab_tcf.v2.publisher_restriction.PubRestrictionEntry.is_consent_required` | دالة |
| `ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_هل_ليجيتيمات_ينتيريست_ريكويريد` | `iab_tcf.v2.publisher_restriction.PubRestrictionEntry.is_legitimate_interest_required` | دالة |
| `ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_هل_نوت_الويد` | `iab_tcf.v2.publisher_restriction.PubRestrictionEntry.is_not_allowed` | دالة |
| `ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_هل_ين_مدى` | `iab_tcf.v2.publisher_restriction.PubRestrictionEntry.is_in_range` | دالة |
| `ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت` | `iab_tcf.v2.non_core_segments.NonCoreSegment` | دالة |
| `ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_اقرأ_بوبليشير_تك` | `iab_tcf.v2.non_core_segments.NonCoreSegment.read_publisher_tc` | دالة |
| `ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_اقرأ_فيندورس` | `iab_tcf.v2.non_core_segments.NonCoreSegment.read_vendors` | دالة |
| `ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_هل_الويد_فيندورس` | `iab_tcf.v2.non_core_segments.NonCoreSegment.is_allowed_vendors` | دالة |
| `ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_هل_بوبليشير_تك` | `iab_tcf.v2.non_core_segments.NonCoreSegment.is_publisher_tc` | دالة |
| `ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_هل_ديسكلوسيد_فيندورس` | `iab_tcf.v2.non_core_segments.NonCoreSegment.is_disclosed_vendors` | دالة |
| `ياب_تكف_ياب_تكف_أساس_64_ديكود` | `iab_tcf.iab_tcf.base64_decode` | دالة |
| `ياب_تكف_ياب_تكف_سيجمينتس` | `iab_tcf.iab_tcf.segments` | دالة |
| `ياب_تكف_ياب_تكف_ف_1_ديكود_ف_1` | `iab_tcf.iab_tcf_v1.decode_v1` | دالة |
| `ياب_تكف_ياب_تكف_ف_1_كونسينت_V_1` | `iab_tcf.iab_tcf_v1.ConsentV1` | دالة |
| `ياب_تكف_ياب_تكف_ف_1_كونسينت_V_1_هل_بوربوس_الويد` | `iab_tcf.iab_tcf_v1.ConsentV1.is_purpose_allowed` | دالة |
| `ياب_تكف_ياب_تكف_ف_1_كونسينت_V_1_هل_فيندور_الويد` | `iab_tcf.iab_tcf_v1.ConsentV1.is_vendor_allowed` | دالة |
| `ياب_تكف_ياب_تكف_ف_2_ديكود_ف_2` | `iab_tcf.iab_tcf_v2.decode_v2` | دالة |
| `ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2` | `iab_tcf.iab_tcf_v2.ConsentV2` | دالة |
| `ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_اقرأ_بوب_ريستريكتيون_ينتريس` | `iab_tcf.iab_tcf_v2.ConsentV2.read_pub_restriction_entries` | دالة |
| `ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_اقرأ_كونسينت_فيندورس` | `iab_tcf.iab_tcf_v2.ConsentV2.read_consent_vendors` | دالة |
| `ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_اقرأ_نون_كور_سيجمينتس` | `iab_tcf.iab_tcf_v2.ConsentV2.read_non_core_segments` | دالة |
| `ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_اقرأ_ينتيريست_فيندورس` | `iab_tcf.iab_tcf_v2.ConsentV2.read_interest_vendors` | دالة |
| `ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_جلب_ريستريكتيون` | `iab_tcf.iab_tcf_v2.ConsentV2.get_restriction` | دالة |
| `ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_هل_بوربوس_الويد` | `iab_tcf.iab_tcf_v2.ConsentV2.is_purpose_allowed` | دالة |
| `ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_هل_فيندور_الويد` | `iab_tcf.iab_tcf_v2.ConsentV2.is_vendor_allowed` | دالة |
| `ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_هل_ينتيريست_الويد` | `iab_tcf.iab_tcf_v2.ConsentV2.is_interest_allowed` | دالة |
| `ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_يملك_بوربوس_ليجيتيمات_ينتيريست` | `iab_tcf.iab_tcf_v2.ConsentV2.has_purpose_legitimate_interest` | دالة |
| `ياب_تكف_ياب_تكف_فيرسيون` | `iab_tcf.iab_tcf.version` | دالة |
| `ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_بوربوس_فلاتلي_NOT_الويد` | `iab_tcf.v2.publisher_restriction.PubRestrictionEntry.PURPOSE_FLATLY_NOT_ALLOWED` | ثابت |
| `ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_ريكوير_كونسينت` | `iab_tcf.v2.publisher_restriction.PubRestrictionEntry.REQUIRE_CONSENT` | ثابت |
| `ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_ريكوير_ليجيتيمات_ينتيريست` | `iab_tcf.v2.publisher_restriction.PubRestrictionEntry.REQUIRE_LEGITIMATE_INTEREST` | ثابت |
| `ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_ونديفينيد` | `iab_tcf.v2.publisher_restriction.PubRestrictionEntry.UNDEFINED` | ثابت |
| `ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_CORE` | `iab_tcf.v2.non_core_segments.NonCoreSegment.CORE` | ثابت |
| `ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_الويد_فيندورس` | `iab_tcf.v2.non_core_segments.NonCoreSegment.ALLOWED_VENDORS` | ثابت |
| `ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_بوبليشير_TC` | `iab_tcf.v2.non_core_segments.NonCoreSegment.PUBLISHER_TC` | ثابت |
| `ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_ديسكلوسيد_فيندورس` | `iab_tcf.v2.non_core_segments.NonCoreSegment.DISCLOSED_VENDORS` | ثابت |
