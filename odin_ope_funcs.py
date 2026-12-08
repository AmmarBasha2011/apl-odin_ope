"""مولّد تلقائياً — مكتبة odin_ope لـ APL.

مكتبة odin_ope للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية odin_ope، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ODIN_OPE_FUNCS = {
    "ودين_وب_بوندل_بويلد_بوندل": "odin_ope.bundle.build_bundle",
    "ودين_وب_بوندل_سيجن_بوندل": "odin_ope.bundle.sign_bundle",
    "ودين_وب_بوندل_فيريفي_بوندل": "odin_ope.bundle.verify_bundle",
    "ودين_وب_بوندل_فيريفي_بوندل_ور_ريس": "odin_ope.bundle.verify_bundle_or_raise",
    "ودين_وب_بوندل_كومبوت_بوندل_سيد": "odin_ope.bundle.compute_bundle_cid",
    "ودين_وب_سيجنيرس_أساس_سيجنير": "odin_ope.signers.BaseSigner",
    "ودين_وب_سيجنيرس_أساس_سيجنير_بوبليك_جوك": "odin_ope.signers.BaseSigner.public_jwk",
    "ودين_وب_سيجنيرس_أساس_سيجنير_سيجن": "odin_ope.signers.BaseSigner.sign",
    "ودين_وب_سيجنيرس_ملف_سيجنير": "odin_ope.signers.FileSigner",
    "ودين_وب_سيجنيرس_ملف_سيجنير_بوبليك_جوك": "odin_ope.signers.FileSigner.public_jwk",
    "ودين_وب_سيجنيرس_ملف_سيجنير_سيجن": "odin_ope.signers.FileSigner.sign",
    "ودين_وب_سيد_كانونيكال_جسون": "odin_ope.cid.canonical_json",
    "ودين_وب_سيد_كومبوت_سيد": "odin_ope.cid.compute_cid",
    "ودين_وب_فيريفي_بويلد_جوكس_فور_سيجنيرس": "odin_ope.verify.build_jwks_for_signers",
    "ودين_وب_فيريفي_فيريفي_ينفيلوب": "odin_ope.verify.verify_envelope",
    "ودين_وب_فيريفي_فيريفي_ينفيلوب_ور_ريس": "odin_ope.verify.verify_envelope_or_raise",
    "ودين_وب_كلي_بويلد_بارسير": "odin_ope.cli.build_parser",
    "ودين_وب_كلي_كمد_سيجن_ينفيلوب": "odin_ope.cli.cmd_sign_envelope",
    "ودين_وب_كلي_كمد_فيريفي_ينفيلوب": "odin_ope.cli.cmd_verify_envelope",
    "ودين_وب_كلي_مين": "odin_ope.cli.main",
    "ودين_وب_موديلس_بوندل_موديل": "odin_ope.models.BundleModel",
    "ودين_وب_موديلس_بوندل_موديل_إلى_قاموس": "odin_ope.models.BundleModel.to_dict",
    "ودين_وب_موديلس_بوندل_موديل_فروم_قاموس": "odin_ope.models.BundleModel.from_dict",
    "ودين_وب_موديلس_ريسيبت_موديل": "odin_ope.models.ReceiptModel",
    "ودين_وب_موديلس_ريسيبت_موديل_إلى_قاموس": "odin_ope.models.ReceiptModel.to_dict",
    "ودين_وب_موديلس_ريسيبت_موديل_فروم_قاموس": "odin_ope.models.ReceiptModel.from_dict",
    "ودين_وب_موديلس_ينفيلوب_موديل": "odin_ope.models.EnvelopeModel",
    "ودين_وب_موديلس_ينفيلوب_موديل_إلى_قاموس": "odin_ope.models.EnvelopeModel.to_dict",
    "ودين_وب_موديلس_ينفيلوب_موديل_فروم_قاموس": "odin_ope.models.EnvelopeModel.from_dict",
    "ودين_وب_وتيلس_ب_64_و_ديكود": "odin_ope.utils.b64u_decode",
    "ودين_وب_وتيلس_ب_64_و_ينكود": "odin_ope.utils.b64u_encode",
    "ودين_وب_وتيلس_جديد_تراك_يد": "odin_ope.utils.new_trace_id",
    "ودين_وب_وتيلس_شا_256_هيكس": "odin_ope.utils.sha256_hex",
    "ودين_وب_وتيلس_نو_وتك_يسو": "odin_ope.utils.now_utc_iso",
    "ودين_وب_يكسيبتيونس_تيميستامب_سكيو": "odin_ope.exceptions.TimestampSkew",
    "ودين_وب_يكسيبتيونس_ريسون_كود": "odin_ope.exceptions.ReasonCode",
    "ودين_وب_يكسيبتيونس_ريسون_كود_فور_استثناء": "odin_ope.exceptions.reason_code_for_exception",
    "ودين_وب_يكسيبتيونس_ستشيما_خطأ": "odin_ope.exceptions.SchemaError",
    "ودين_وب_يكسيبتيونس_سيجناتور_ينفاليد": "odin_ope.exceptions.SignatureInvalid",
    "ودين_وب_يكسيبتيونس_سيد_ميسماتش": "odin_ope.exceptions.CidMismatch",
    "ودين_وب_يكسيبتيونس_كيد_نوت_فاوند": "odin_ope.exceptions.KidNotFound",
    "ودين_وب_يكسيبتيونس_منتهي": "odin_ope.exceptions.Expired",
    "ودين_وب_يكسيبتيونس_ميسينج_سيج_ور_كيد": "odin_ope.exceptions.MissingSigOrKid",
    "ودين_وب_يكسيبتيونس_نوت_يت_فاليد": "odin_ope.exceptions.NotYetValid",
    "ودين_وب_يكسيبتيونس_ودين_OPE_خطأ": "odin_ope.exceptions.OdinOPEError",
    "ودين_وب_ينفيلوب_بويلد_ينفيلوب": "odin_ope.envelope.build_envelope",
    "ودين_وب_ينفيلوب_سيجن_ينفيلوب": "odin_ope.envelope.sign_envelope",
}

ODIN_OPE_CONSTS = {
    "ودين_وب_فيريفي_ميساج_فورمات_فيرسيون": "odin_ope.verify.MESSAGE_FORMAT_VERSION",
    "ودين_وب_كونستانتس_ميساج_فورمات_فيرسيون": "odin_ope.constants.MESSAGE_FORMAT_VERSION",
    "ودين_وب_ميساج_فورمات_فيرسيون": "odin_ope.MESSAGE_FORMAT_VERSION",
    "ودين_وب_يكسيبتيونس_ريسون_كود_CID_ميسماتش": "odin_ope.exceptions.ReasonCode.CID_MISMATCH",
    "ودين_وب_يكسيبتيونس_ريسون_كود_KID_NOT_FOUND": "odin_ope.exceptions.ReasonCode.KID_NOT_FOUND",
    "ودين_وب_يكسيبتيونس_ريسون_كود_NOT_YET_VALID": "odin_ope.exceptions.ReasonCode.NOT_YET_VALID",
    "ودين_وب_يكسيبتيونس_ريسون_كود_تيميستامب_SKEW": "odin_ope.exceptions.ReasonCode.TIMESTAMP_SKEW",
    "ودين_وب_يكسيبتيونس_ريسون_كود_ستشيما_ERROR": "odin_ope.exceptions.ReasonCode.SCHEMA_ERROR",
    "ودين_وب_يكسيبتيونس_ريسون_كود_سيجناتور_ينفاليد": "odin_ope.exceptions.ReasonCode.SIGNATURE_INVALID",
    "ودين_وب_يكسيبتيونس_ريسون_كود_منتهي": "odin_ope.exceptions.ReasonCode.EXPIRED",
    "ودين_وب_يكسيبتيونس_ريسون_كود_ميسينج_SIG_OR_KID": "odin_ope.exceptions.ReasonCode.MISSING_SIG_OR_KID",
}

IMPORT_MODULES = ['odin_ope', 'odin_ope.bundle', 'odin_ope.cid', 'odin_ope.cli', 'odin_ope.constants', 'odin_ope.envelope', 'odin_ope.exceptions', 'odin_ope.models', 'odin_ope.signers', 'odin_ope.utils', 'odin_ope.verify']
IMPORT_CHECK = r"(?<![\w.])(?:odin_ope)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ODIN_OPE_HELP = [
    "# odin_ope - مكتبة odin_ope للغة APL",
]

_ODIN_OPE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _odin_ope_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ODIN_OPE_CONSTS:
        return ODIN_OPE_CONSTS[word]
    if word in ODIN_OPE_FUNCS:
        return ODIN_OPE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ODIN_OPE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ODIN_OPE_TOKEN.sub(_odin_ope_replace, text)
