Last updated: 2026-12-05

# مكتبة carelytics للغة APL

مكتبة carelytics للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `carelytics`.

## التثبيت

```
عمار مكتبة تحميل carelytics
```

أو من داخل مشروعك:

```apl
استورد carelytics
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `carelytics`، فلازم تكون متسطبة:

```
pip install carelytics
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 41، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاريليتيكس_باتينت_باتينت_فرام` | `carelytics.patient.PatientFrame` | دالة |
| `كاريليتيكس_باتينت_باتينت_فرام_ديدينتيفي` | `carelytics.patient.PatientFrame.deidentify` | دالة |
| `كاريليتيكس_باتينت_باتينت_فرام_ريدميسيون_معدل` | `carelytics.patient.PatientFrame.readmission_rate` | دالة |
| `كاريليتيكس_باتينت_باتينت_فرام_طول_من_ستي_متوسط` | `carelytics.patient.PatientFrame.length_of_stay_mean` | دالة |
| `كاريليتيكس_فهير_بارسير_بارس_فهير_بوندل` | `carelytics.fhir.parser.parse_fhir_bundle` | دالة |
| `كاريليتيكس_فهير_فهير_اناليزير_FHIR_اناليزير` | `carelytics.fhir.fhir_analyzer.FHIRAnalyzer` | دالة |
| `كاريليتيكس_فهير_فهير_اناليزير_FHIR_اناليزير_تشيك_ميسينج_فيلدس` | `carelytics.fhir.fhir_analyzer.FHIRAnalyzer.check_missing_fields` | دالة |
| `كاريليتيكس_فهير_فهير_اناليزير_FHIR_اناليزير_جينيرات_ريبورت` | `carelytics.fhir.fhir_analyzer.FHIRAnalyzer.generate_report` | دالة |
| `كاريليتيكس_فهير_فهير_اناليزير_FHIR_اناليزير_ريساورك_عدد` | `carelytics.fhir.fhir_analyzer.FHIRAnalyzer.resource_count` | دالة |
| `كاريليتيكس_فهير_فهير_اناليزير_FHIR_اناليزير_سوماريز_وبسيرفاتيونس` | `carelytics.fhir.fhir_analyzer.FHIRAnalyzer.summarize_observations` | دالة |
| `كاريليتيكس_فهير_فهير_مابير_FHIR_مابير` | `carelytics.fhir.fhir_mapper.FHIRMapper` | دالة |
| `كاريليتيكس_فهير_فهير_مابير_FHIR_مابير_طبّق_باتينت` | `carelytics.fhir.fhir_mapper.FHIRMapper.map_patient` | دالة |
| `كاريليتيكس_فهير_فهير_مابير_FHIR_مابير_طبّق_وبسيرفاتيون` | `carelytics.fhir.fhir_mapper.FHIRMapper.map_observation` | دالة |
| `كاريليتيكس_فهير_فهير_مابير_FHIR_مابير_يكسبورت_بوندل` | `carelytics.fhir.fhir_mapper.FHIRMapper.export_bundle` | دالة |
| `كاريليتيكس_فيتالس_فيتال_فرام` | `carelytics.vitals.VitalFrame` | دالة |
| `كاريليتيكس_فيتالس_فيتال_فرام_ديتيكت_اوتليرس` | `carelytics.vitals.VitalFrame.detect_outliers` | دالة |
| `كاريليتيكس_فيتالس_فيتال_فرام_رولينج_متوسط` | `carelytics.vitals.VitalFrame.rolling_average` | دالة |
| `كاريليتيكس_فيتالس_فيتال_فرام_فيتال_سوماري` | `carelytics.vitals.VitalFrame.vital_summary` | دالة |
| `كاريليتيكس_كليمس_كليم_فرام` | `carelytics.claims.ClaimFrame` | دالة |
| `كاريليتيكس_كليمس_كليم_فرام_دينيال_معدل` | `carelytics.claims.ClaimFrame.denial_rate` | دالة |
| `كاريليتيكس_كليمس_كليم_فرام_ريفينوي_يفيسينسي` | `carelytics.claims.ClaimFrame.revenue_efficiency` | دالة |
| `كاريليتيكس_كليمس_كليم_فرام_كلين_كوديس` | `carelytics.claims.ClaimFrame.clean_codes` | دالة |
| `كاريليتيكس_كليمس_كليم_فرام_متوسط_بيمينت_تأخير` | `carelytics.claims.ClaimFrame.average_payment_delay` | دالة |
| `كاريليتيكس_لاب_لاب_فرام` | `carelytics.lab.LabFrame` | دالة |
| `كاريليتيكس_لاب_لاب_فرام_ابنورمال_معدل` | `carelytics.lab.LabFrame.abnormal_rate` | دالة |
| `كاريليتيكس_لاب_لاب_فرام_علم_ابنورمال` | `carelytics.lab.LabFrame.flag_abnormal` | دالة |
| `كاريليتيكس_لاب_لاب_فرام_لاب_تريندس` | `carelytics.lab.LabFrame.lab_trends` | دالة |
| `كاريليتيكس_موديلس_دينيال_بريديكتيون_بريديكت_كليم_دينيالس` | `carelytics.models.denial_prediction.predict_claim_denials` | دالة |
| `كاريليتيكس_موديلس_ريدميسيون_بريديكت_ريدميسيون` | `carelytics.models.readmission.predict_readmission` | دالة |
| `كاريليتيكس_وتيلس_ديد_ماسك_في` | `carelytics.utils.deid.mask_phi` | دالة |
| `كاريليتيكس_وتيلس_ديد_هاش_يدينتيفير` | `carelytics.utils.deid.hash_identifier` | دالة |
| `كاريليتيكس_وتيلس_ديد_وفسيت_داتيس` | `carelytics.utils.deid.offset_dates` | دالة |
| `كاريليتيكس_وتيلس_فاليداتور_فاليدات_داتاتيبيس` | `carelytics.utils.validator.validate_datatypes` | دالة |
| `كاريليتيكس_وتيلس_فاليداتور_فاليدات_كولومنس` | `carelytics.utils.validator.validate_columns` | دالة |
| `كاريليتيكس_وتيلس_كلينير_ستاندارديز_نص` | `carelytics.utils.cleaner.standardize_text` | دالة |
| `كاريليتيكس_وتيلس_كلينير_فيل_ميسينج` | `carelytics.utils.cleaner.fill_missing` | دالة |
| `كاريليتيكس_وتيلس_كلينير_كلين_داتيس` | `carelytics.utils.cleaner.clean_dates` | دالة |
| `كاريليتيكس_ينكاونتير_ينكاونتير_فرام` | `carelytics.encounter.EncounterFrame` | دالة |
| `كاريليتيكس_ينكاونتير_ينكاونتير_فرام_إجمالي_ينكاونتيرس` | `carelytics.encounter.EncounterFrame.total_encounters` | دالة |
| `كاريليتيكس_ينكاونتير_ينكاونتير_فرام_متوسط_طول_من_ستي` | `carelytics.encounter.EncounterFrame.average_length_of_stay` | دالة |
| `كاريليتيكس_ينكاونتير_ينكاونتير_فرام_ينكاونتيرس_بير_باتينت` | `carelytics.encounter.EncounterFrame.encounters_per_patient` | دالة |
