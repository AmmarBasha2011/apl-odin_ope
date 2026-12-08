# مكتبة odin_ope للغة APL

مكتبة odin_ope للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `odin_ope`.

## التثبيت

```
عمار مكتبة تحميل odin_ope
```

أو من داخل مشروعك:

```apl
استورد odin_ope
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `odin_ope`، فلازم تكون متسطبة:

```
pip install odin-ope
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 47، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ودين_وب_بوندل_بويلد_بوندل` | `odin_ope.bundle.build_bundle` | دالة |
| `ودين_وب_بوندل_سيجن_بوندل` | `odin_ope.bundle.sign_bundle` | دالة |
| `ودين_وب_بوندل_فيريفي_بوندل` | `odin_ope.bundle.verify_bundle` | دالة |
| `ودين_وب_بوندل_فيريفي_بوندل_ور_ريس` | `odin_ope.bundle.verify_bundle_or_raise` | دالة |
| `ودين_وب_بوندل_كومبوت_بوندل_سيد` | `odin_ope.bundle.compute_bundle_cid` | دالة |
| `ودين_وب_سيجنيرس_أساس_سيجنير` | `odin_ope.signers.BaseSigner` | دالة |
| `ودين_وب_سيجنيرس_أساس_سيجنير_بوبليك_جوك` | `odin_ope.signers.BaseSigner.public_jwk` | دالة |
| `ودين_وب_سيجنيرس_أساس_سيجنير_سيجن` | `odin_ope.signers.BaseSigner.sign` | دالة |
| `ودين_وب_سيجنيرس_ملف_سيجنير` | `odin_ope.signers.FileSigner` | دالة |
| `ودين_وب_سيجنيرس_ملف_سيجنير_بوبليك_جوك` | `odin_ope.signers.FileSigner.public_jwk` | دالة |
| `ودين_وب_سيجنيرس_ملف_سيجنير_سيجن` | `odin_ope.signers.FileSigner.sign` | دالة |
| `ودين_وب_سيد_كانونيكال_جسون` | `odin_ope.cid.canonical_json` | دالة |
| `ودين_وب_سيد_كومبوت_سيد` | `odin_ope.cid.compute_cid` | دالة |
| `ودين_وب_فيريفي_بويلد_جوكس_فور_سيجنيرس` | `odin_ope.verify.build_jwks_for_signers` | دالة |
| `ودين_وب_فيريفي_فيريفي_ينفيلوب` | `odin_ope.verify.verify_envelope` | دالة |
| `ودين_وب_فيريفي_فيريفي_ينفيلوب_ور_ريس` | `odin_ope.verify.verify_envelope_or_raise` | دالة |
| `ودين_وب_كلي_بويلد_بارسير` | `odin_ope.cli.build_parser` | دالة |
| `ودين_وب_كلي_كمد_سيجن_ينفيلوب` | `odin_ope.cli.cmd_sign_envelope` | دالة |
| `ودين_وب_كلي_كمد_فيريفي_ينفيلوب` | `odin_ope.cli.cmd_verify_envelope` | دالة |
| `ودين_وب_كلي_مين` | `odin_ope.cli.main` | دالة |
| `ودين_وب_موديلس_بوندل_موديل` | `odin_ope.models.BundleModel` | دالة |
| `ودين_وب_موديلس_بوندل_موديل_إلى_قاموس` | `odin_ope.models.BundleModel.to_dict` | دالة |
| `ودين_وب_موديلس_بوندل_موديل_فروم_قاموس` | `odin_ope.models.BundleModel.from_dict` | دالة |
| `ودين_وب_موديلس_ريسيبت_موديل` | `odin_ope.models.ReceiptModel` | دالة |
| `ودين_وب_موديلس_ريسيبت_موديل_إلى_قاموس` | `odin_ope.models.ReceiptModel.to_dict` | دالة |
| `ودين_وب_موديلس_ريسيبت_موديل_فروم_قاموس` | `odin_ope.models.ReceiptModel.from_dict` | دالة |
| `ودين_وب_موديلس_ينفيلوب_موديل` | `odin_ope.models.EnvelopeModel` | دالة |
| `ودين_وب_موديلس_ينفيلوب_موديل_إلى_قاموس` | `odin_ope.models.EnvelopeModel.to_dict` | دالة |
| `ودين_وب_موديلس_ينفيلوب_موديل_فروم_قاموس` | `odin_ope.models.EnvelopeModel.from_dict` | دالة |
| `ودين_وب_وتيلس_ب_64_و_ديكود` | `odin_ope.utils.b64u_decode` | دالة |
| `ودين_وب_وتيلس_ب_64_و_ينكود` | `odin_ope.utils.b64u_encode` | دالة |
| `ودين_وب_وتيلس_جديد_تراك_يد` | `odin_ope.utils.new_trace_id` | دالة |
| `ودين_وب_وتيلس_شا_256_هيكس` | `odin_ope.utils.sha256_hex` | دالة |
| `ودين_وب_وتيلس_نو_وتك_يسو` | `odin_ope.utils.now_utc_iso` | دالة |
| `ودين_وب_يكسيبتيونس_تيميستامب_سكيو` | `odin_ope.exceptions.TimestampSkew` | دالة |
| `ودين_وب_يكسيبتيونس_ريسون_كود` | `odin_ope.exceptions.ReasonCode` | دالة |
| `ودين_وب_يكسيبتيونس_ريسون_كود_فور_استثناء` | `odin_ope.exceptions.reason_code_for_exception` | دالة |
| `ودين_وب_يكسيبتيونس_ستشيما_خطأ` | `odin_ope.exceptions.SchemaError` | دالة |
| `ودين_وب_يكسيبتيونس_سيجناتور_ينفاليد` | `odin_ope.exceptions.SignatureInvalid` | دالة |
| `ودين_وب_يكسيبتيونس_سيد_ميسماتش` | `odin_ope.exceptions.CidMismatch` | دالة |
| `ودين_وب_يكسيبتيونس_كيد_نوت_فاوند` | `odin_ope.exceptions.KidNotFound` | دالة |
| `ودين_وب_يكسيبتيونس_منتهي` | `odin_ope.exceptions.Expired` | دالة |
| `ودين_وب_يكسيبتيونس_ميسينج_سيج_ور_كيد` | `odin_ope.exceptions.MissingSigOrKid` | دالة |
| `ودين_وب_يكسيبتيونس_نوت_يت_فاليد` | `odin_ope.exceptions.NotYetValid` | دالة |
| `ودين_وب_يكسيبتيونس_ودين_OPE_خطأ` | `odin_ope.exceptions.OdinOPEError` | دالة |
| `ودين_وب_ينفيلوب_بويلد_ينفيلوب` | `odin_ope.envelope.build_envelope` | دالة |
| `ودين_وب_ينفيلوب_سيجن_ينفيلوب` | `odin_ope.envelope.sign_envelope` | دالة |
| `ودين_وب_فيريفي_ميساج_فورمات_فيرسيون` | `odin_ope.verify.MESSAGE_FORMAT_VERSION` | ثابت |
| `ودين_وب_كونستانتس_ميساج_فورمات_فيرسيون` | `odin_ope.constants.MESSAGE_FORMAT_VERSION` | ثابت |
| `ودين_وب_ميساج_فورمات_فيرسيون` | `odin_ope.MESSAGE_FORMAT_VERSION` | ثابت |
| `ودين_وب_يكسيبتيونس_ريسون_كود_CID_ميسماتش` | `odin_ope.exceptions.ReasonCode.CID_MISMATCH` | ثابت |
| `ودين_وب_يكسيبتيونس_ريسون_كود_KID_NOT_FOUND` | `odin_ope.exceptions.ReasonCode.KID_NOT_FOUND` | ثابت |
| `ودين_وب_يكسيبتيونس_ريسون_كود_NOT_YET_VALID` | `odin_ope.exceptions.ReasonCode.NOT_YET_VALID` | ثابت |
| `ودين_وب_يكسيبتيونس_ريسون_كود_تيميستامب_SKEW` | `odin_ope.exceptions.ReasonCode.TIMESTAMP_SKEW` | ثابت |
| `ودين_وب_يكسيبتيونس_ريسون_كود_ستشيما_ERROR` | `odin_ope.exceptions.ReasonCode.SCHEMA_ERROR` | ثابت |
| `ودين_وب_يكسيبتيونس_ريسون_كود_سيجناتور_ينفاليد` | `odin_ope.exceptions.ReasonCode.SIGNATURE_INVALID` | ثابت |
| `ودين_وب_يكسيبتيونس_ريسون_كود_منتهي` | `odin_ope.exceptions.ReasonCode.EXPIRED` | ثابت |
| `ودين_وب_يكسيبتيونس_ريسون_كود_ميسينج_SIG_OR_KID` | `odin_ope.exceptions.ReasonCode.MISSING_SIG_OR_KID` | ثابت |
