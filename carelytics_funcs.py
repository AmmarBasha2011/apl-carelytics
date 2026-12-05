"""مولّد تلقائياً — مكتبة carelytics لـ APL.

مكتبة carelytics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية carelytics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CARELYTICS_FUNCS = {
    "كاريليتيكس_باتينت_باتينت_فرام": "carelytics.patient.PatientFrame",
    "كاريليتيكس_باتينت_باتينت_فرام_ديدينتيفي": "carelytics.patient.PatientFrame.deidentify",
    "كاريليتيكس_باتينت_باتينت_فرام_ريدميسيون_معدل": "carelytics.patient.PatientFrame.readmission_rate",
    "كاريليتيكس_باتينت_باتينت_فرام_طول_من_ستي_متوسط": "carelytics.patient.PatientFrame.length_of_stay_mean",
    "كاريليتيكس_فهير_بارسير_بارس_فهير_بوندل": "carelytics.fhir.parser.parse_fhir_bundle",
    "كاريليتيكس_فهير_فهير_اناليزير_FHIR_اناليزير": "carelytics.fhir.fhir_analyzer.FHIRAnalyzer",
    "كاريليتيكس_فهير_فهير_اناليزير_FHIR_اناليزير_تشيك_ميسينج_فيلدس": "carelytics.fhir.fhir_analyzer.FHIRAnalyzer.check_missing_fields",
    "كاريليتيكس_فهير_فهير_اناليزير_FHIR_اناليزير_جينيرات_ريبورت": "carelytics.fhir.fhir_analyzer.FHIRAnalyzer.generate_report",
    "كاريليتيكس_فهير_فهير_اناليزير_FHIR_اناليزير_ريساورك_عدد": "carelytics.fhir.fhir_analyzer.FHIRAnalyzer.resource_count",
    "كاريليتيكس_فهير_فهير_اناليزير_FHIR_اناليزير_سوماريز_وبسيرفاتيونس": "carelytics.fhir.fhir_analyzer.FHIRAnalyzer.summarize_observations",
    "كاريليتيكس_فهير_فهير_مابير_FHIR_مابير": "carelytics.fhir.fhir_mapper.FHIRMapper",
    "كاريليتيكس_فهير_فهير_مابير_FHIR_مابير_طبّق_باتينت": "carelytics.fhir.fhir_mapper.FHIRMapper.map_patient",
    "كاريليتيكس_فهير_فهير_مابير_FHIR_مابير_طبّق_وبسيرفاتيون": "carelytics.fhir.fhir_mapper.FHIRMapper.map_observation",
    "كاريليتيكس_فهير_فهير_مابير_FHIR_مابير_يكسبورت_بوندل": "carelytics.fhir.fhir_mapper.FHIRMapper.export_bundle",
    "كاريليتيكس_فيتالس_فيتال_فرام": "carelytics.vitals.VitalFrame",
    "كاريليتيكس_فيتالس_فيتال_فرام_ديتيكت_اوتليرس": "carelytics.vitals.VitalFrame.detect_outliers",
    "كاريليتيكس_فيتالس_فيتال_فرام_رولينج_متوسط": "carelytics.vitals.VitalFrame.rolling_average",
    "كاريليتيكس_فيتالس_فيتال_فرام_فيتال_سوماري": "carelytics.vitals.VitalFrame.vital_summary",
    "كاريليتيكس_كليمس_كليم_فرام": "carelytics.claims.ClaimFrame",
    "كاريليتيكس_كليمس_كليم_فرام_دينيال_معدل": "carelytics.claims.ClaimFrame.denial_rate",
    "كاريليتيكس_كليمس_كليم_فرام_ريفينوي_يفيسينسي": "carelytics.claims.ClaimFrame.revenue_efficiency",
    "كاريليتيكس_كليمس_كليم_فرام_كلين_كوديس": "carelytics.claims.ClaimFrame.clean_codes",
    "كاريليتيكس_كليمس_كليم_فرام_متوسط_بيمينت_تأخير": "carelytics.claims.ClaimFrame.average_payment_delay",
    "كاريليتيكس_لاب_لاب_فرام": "carelytics.lab.LabFrame",
    "كاريليتيكس_لاب_لاب_فرام_ابنورمال_معدل": "carelytics.lab.LabFrame.abnormal_rate",
    "كاريليتيكس_لاب_لاب_فرام_علم_ابنورمال": "carelytics.lab.LabFrame.flag_abnormal",
    "كاريليتيكس_لاب_لاب_فرام_لاب_تريندس": "carelytics.lab.LabFrame.lab_trends",
    "كاريليتيكس_موديلس_دينيال_بريديكتيون_بريديكت_كليم_دينيالس": "carelytics.models.denial_prediction.predict_claim_denials",
    "كاريليتيكس_موديلس_ريدميسيون_بريديكت_ريدميسيون": "carelytics.models.readmission.predict_readmission",
    "كاريليتيكس_وتيلس_ديد_ماسك_في": "carelytics.utils.deid.mask_phi",
    "كاريليتيكس_وتيلس_ديد_هاش_يدينتيفير": "carelytics.utils.deid.hash_identifier",
    "كاريليتيكس_وتيلس_ديد_وفسيت_داتيس": "carelytics.utils.deid.offset_dates",
    "كاريليتيكس_وتيلس_فاليداتور_فاليدات_داتاتيبيس": "carelytics.utils.validator.validate_datatypes",
    "كاريليتيكس_وتيلس_فاليداتور_فاليدات_كولومنس": "carelytics.utils.validator.validate_columns",
    "كاريليتيكس_وتيلس_كلينير_ستاندارديز_نص": "carelytics.utils.cleaner.standardize_text",
    "كاريليتيكس_وتيلس_كلينير_فيل_ميسينج": "carelytics.utils.cleaner.fill_missing",
    "كاريليتيكس_وتيلس_كلينير_كلين_داتيس": "carelytics.utils.cleaner.clean_dates",
    "كاريليتيكس_ينكاونتير_ينكاونتير_فرام": "carelytics.encounter.EncounterFrame",
    "كاريليتيكس_ينكاونتير_ينكاونتير_فرام_إجمالي_ينكاونتيرس": "carelytics.encounter.EncounterFrame.total_encounters",
    "كاريليتيكس_ينكاونتير_ينكاونتير_فرام_متوسط_طول_من_ستي": "carelytics.encounter.EncounterFrame.average_length_of_stay",
    "كاريليتيكس_ينكاونتير_ينكاونتير_فرام_ينكاونتيرس_بير_باتينت": "carelytics.encounter.EncounterFrame.encounters_per_patient",
}

CARELYTICS_CONSTS = {
}

IMPORT_MODULES = ['carelytics', 'carelytics.claims', 'carelytics.encounter', 'carelytics.fhir.fhir_analyzer', 'carelytics.fhir.fhir_mapper', 'carelytics.fhir.parser', 'carelytics.lab', 'carelytics.models.denial_prediction', 'carelytics.models.readmission', 'carelytics.patient', 'carelytics.utils.cleaner', 'carelytics.utils.deid', 'carelytics.utils.validator', 'carelytics.vitals']
IMPORT_CHECK = r"(?<![\w.])(?:carelytics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CARELYTICS_HELP = [
    "# carelytics - مكتبة carelytics للغة APL",
]

_CARELYTICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _carelytics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CARELYTICS_CONSTS:
        return CARELYTICS_CONSTS[word]
    if word in CARELYTICS_FUNCS:
        return CARELYTICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CARELYTICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CARELYTICS_TOKEN.sub(_carelytics_replace, text)
