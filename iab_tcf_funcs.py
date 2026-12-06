"""مولّد تلقائياً — مكتبة iab_tcf لـ APL.

مكتبة iab_tcf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iab_tcf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IAB_TCF_FUNCS = {
    "ياب_تكف_بيتس_ريدير": "iab_tcf.bits.Reader",
    "ياب_تكف_بيتس_ريدير_اقرأ_بيتس": "iab_tcf.bits.Reader.read_bits",
    "ياب_تكف_بيتس_ريدير_اقرأ_بيتفيلد": "iab_tcf.bits.Reader.read_bitfield",
    "ياب_تكف_بيتس_ريدير_اقرأ_تشاراكتير": "iab_tcf.bits.Reader.read_character",
    "ياب_تكف_بيتس_ريدير_اقرأ_صحيح": "iab_tcf.bits.Reader.read_int",
    "ياب_تكف_بيتس_ريدير_اقرأ_مدى": "iab_tcf.bits.Reader.read_range",
    "ياب_تكف_بيتس_ريدير_اقرأ_منطقي": "iab_tcf.bits.Reader.read_bool",
    "ياب_تكف_بيتس_ريدير_اقرأ_نص": "iab_tcf.bits.Reader.read_string",
    "ياب_تكف_بيتس_ريدير_اقرأ_وقت": "iab_tcf.bits.Reader.read_time",
    "ياب_تكف_ديكود": "iab_tcf.decode",
    "ياب_تكف_ف_2_بوبليشير_تك_بوب_TC_ينتري": "iab_tcf.v2.publisher_tc.PubTCEntry",
    "ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري": "iab_tcf.v2.publisher_restriction.PubRestrictionEntry",
    "ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_هل_بوبليشير_ريستريكتيد": "iab_tcf.v2.publisher_restriction.PubRestrictionEntry.is_publisher_restricted",
    "ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_هل_كونسينت_ريكويريد": "iab_tcf.v2.publisher_restriction.PubRestrictionEntry.is_consent_required",
    "ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_هل_ليجيتيمات_ينتيريست_ريكويريد": "iab_tcf.v2.publisher_restriction.PubRestrictionEntry.is_legitimate_interest_required",
    "ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_هل_نوت_الويد": "iab_tcf.v2.publisher_restriction.PubRestrictionEntry.is_not_allowed",
    "ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_هل_ين_مدى": "iab_tcf.v2.publisher_restriction.PubRestrictionEntry.is_in_range",
    "ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت": "iab_tcf.v2.non_core_segments.NonCoreSegment",
    "ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_اقرأ_بوبليشير_تك": "iab_tcf.v2.non_core_segments.NonCoreSegment.read_publisher_tc",
    "ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_اقرأ_فيندورس": "iab_tcf.v2.non_core_segments.NonCoreSegment.read_vendors",
    "ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_هل_الويد_فيندورس": "iab_tcf.v2.non_core_segments.NonCoreSegment.is_allowed_vendors",
    "ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_هل_بوبليشير_تك": "iab_tcf.v2.non_core_segments.NonCoreSegment.is_publisher_tc",
    "ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_هل_ديسكلوسيد_فيندورس": "iab_tcf.v2.non_core_segments.NonCoreSegment.is_disclosed_vendors",
    "ياب_تكف_ياب_تكف_أساس_64_ديكود": "iab_tcf.iab_tcf.base64_decode",
    "ياب_تكف_ياب_تكف_سيجمينتس": "iab_tcf.iab_tcf.segments",
    "ياب_تكف_ياب_تكف_ف_1_ديكود_ف_1": "iab_tcf.iab_tcf_v1.decode_v1",
    "ياب_تكف_ياب_تكف_ف_1_كونسينت_V_1": "iab_tcf.iab_tcf_v1.ConsentV1",
    "ياب_تكف_ياب_تكف_ف_1_كونسينت_V_1_هل_بوربوس_الويد": "iab_tcf.iab_tcf_v1.ConsentV1.is_purpose_allowed",
    "ياب_تكف_ياب_تكف_ف_1_كونسينت_V_1_هل_فيندور_الويد": "iab_tcf.iab_tcf_v1.ConsentV1.is_vendor_allowed",
    "ياب_تكف_ياب_تكف_ف_2_ديكود_ف_2": "iab_tcf.iab_tcf_v2.decode_v2",
    "ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2": "iab_tcf.iab_tcf_v2.ConsentV2",
    "ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_اقرأ_بوب_ريستريكتيون_ينتريس": "iab_tcf.iab_tcf_v2.ConsentV2.read_pub_restriction_entries",
    "ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_اقرأ_كونسينت_فيندورس": "iab_tcf.iab_tcf_v2.ConsentV2.read_consent_vendors",
    "ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_اقرأ_نون_كور_سيجمينتس": "iab_tcf.iab_tcf_v2.ConsentV2.read_non_core_segments",
    "ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_اقرأ_ينتيريست_فيندورس": "iab_tcf.iab_tcf_v2.ConsentV2.read_interest_vendors",
    "ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_جلب_ريستريكتيون": "iab_tcf.iab_tcf_v2.ConsentV2.get_restriction",
    "ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_هل_بوربوس_الويد": "iab_tcf.iab_tcf_v2.ConsentV2.is_purpose_allowed",
    "ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_هل_فيندور_الويد": "iab_tcf.iab_tcf_v2.ConsentV2.is_vendor_allowed",
    "ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_هل_ينتيريست_الويد": "iab_tcf.iab_tcf_v2.ConsentV2.is_interest_allowed",
    "ياب_تكف_ياب_تكف_ف_2_كونسينت_V_2_يملك_بوربوس_ليجيتيمات_ينتيريست": "iab_tcf.iab_tcf_v2.ConsentV2.has_purpose_legitimate_interest",
    "ياب_تكف_ياب_تكف_فيرسيون": "iab_tcf.iab_tcf.version",
}

IAB_TCF_CONSTS = {
    "ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_بوربوس_فلاتلي_NOT_الويد": "iab_tcf.v2.publisher_restriction.PubRestrictionEntry.PURPOSE_FLATLY_NOT_ALLOWED",
    "ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_ريكوير_كونسينت": "iab_tcf.v2.publisher_restriction.PubRestrictionEntry.REQUIRE_CONSENT",
    "ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_ريكوير_ليجيتيمات_ينتيريست": "iab_tcf.v2.publisher_restriction.PubRestrictionEntry.REQUIRE_LEGITIMATE_INTEREST",
    "ياب_تكف_ف_2_بوبليشير_ريستريكتيون_بوب_ريستريكتيون_ينتري_ونديفينيد": "iab_tcf.v2.publisher_restriction.PubRestrictionEntry.UNDEFINED",
    "ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_CORE": "iab_tcf.v2.non_core_segments.NonCoreSegment.CORE",
    "ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_الويد_فيندورس": "iab_tcf.v2.non_core_segments.NonCoreSegment.ALLOWED_VENDORS",
    "ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_بوبليشير_TC": "iab_tcf.v2.non_core_segments.NonCoreSegment.PUBLISHER_TC",
    "ياب_تكف_ف_2_نون_كور_سيجمينتس_نون_كور_سيجمينت_ديسكلوسيد_فيندورس": "iab_tcf.v2.non_core_segments.NonCoreSegment.DISCLOSED_VENDORS",
}

IMPORT_MODULES = ['iab_tcf', 'iab_tcf.bits', 'iab_tcf.iab_tcf', 'iab_tcf.iab_tcf_v1', 'iab_tcf.iab_tcf_v2', 'iab_tcf.v2.non_core_segments', 'iab_tcf.v2.publisher_restriction', 'iab_tcf.v2.publisher_tc']
IMPORT_CHECK = r"(?<![\w.])(?:iab_tcf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IAB_TCF_HELP = [
    "# iab_tcf - مكتبة iab_tcf للغة APL",
]

_IAB_TCF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iab_tcf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IAB_TCF_CONSTS:
        return IAB_TCF_CONSTS[word]
    if word in IAB_TCF_FUNCS:
        return IAB_TCF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IAB_TCF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IAB_TCF_TOKEN.sub(_iab_tcf_replace, text)
