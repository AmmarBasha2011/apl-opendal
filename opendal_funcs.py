"""مولّد تلقائياً — مكتبة opendal لـ APL.

مكتبة opendal للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opendal، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENDAL_FUNCS = {
    "وبيندال_إعداد_B_2_إعداد": "opendal.config.B2Config",
    "وبيندال_إعداد_S_3_إعداد": "opendal.config.S3Config",
    "وبيندال_إعداد_ازبلوب_إعداد": "opendal.config.AzblobConfig",
    "وبيندال_إعداد_ازدلس_إعداد": "opendal.config.AzdlsConfig",
    "وبيندال_إعداد_ازفيل_إعداد": "opendal.config.AzfileConfig",
    "وبيندال_إعداد_الوكسيو_إعداد": "opendal.config.AlluxioConfig",
    "وبيندال_إعداد_اليون_دريف_إعداد": "opendal.config.AliyunDriveConfig",
    "وبيندال_إعداد_بوستجريسقل_إعداد": "opendal.config.PostgresqlConfig",
    "وبيندال_إعداد_بيرسي_إعداد": "opendal.config.PersyConfig",
    "وبيندال_إعداد_توس_إعداد": "opendal.config.TosConfig",
    "وبيندال_إعداد_جدريف_إعداد": "opendal.config.GdriveConfig",
    "وبيندال_إعداد_جريدفس_إعداد": "opendal.config.GridfsConfig",
    "وبيندال_إعداد_جكس_إعداد": "opendal.config.GcsConfig",
    "وبيندال_إعداد_جكس_جربك_إعداد": "opendal.config.GcsGrpcConfig",
    "وبيندال_إعداد_داشماب_إعداد": "opendal.config.DashmapConfig",
    "وبيندال_إعداد_دروبوكس_إعداد": "opendal.config.DropboxConfig",
    "وبيندال_إعداد_ريدب_إعداد": "opendal.config.RedbConfig",
    "وبيندال_إعداد_ريديس_إعداد": "opendal.config.RedisConfig",
    "وبيندال_إعداد_سفتب_إعداد": "opendal.config.SftpConfig",
    "وبيندال_إعداد_سقليت_إعداد": "opendal.config.SqliteConfig",
    "وبيندال_إعداد_سليد_إعداد": "opendal.config.SledConfig",
    "وبيندال_إعداد_سويفت_إعداد": "opendal.config.SwiftConfig",
    "وبيندال_إعداد_سيفيل_إعداد": "opendal.config.SeafileConfig",
    "وبيندال_إعداد_غاك_إعداد": "opendal.config.GhacConfig",
    "وبيندال_إعداد_فتب_إعداد": "opendal.config.FtpConfig",
    "وبيندال_إعداد_فس_إعداد": "opendal.config.FsConfig",
    "وبيندال_إعداد_فيرسيل_ارتيفاكتس_إعداد": "opendal.config.VercelArtifactsConfig",
    "وبيندال_إعداد_فيرسيل_بلوب_إعداد": "opendal.config.VercelBlobConfig",
    "وبيندال_إعداد_كاكاتش_إعداد": "opendal.config.CacacheConfig",
    "وبيندال_إعداد_كلاودفلار_كف_إعداد": "opendal.config.CloudflareKvConfig",
    "وبيندال_إعداد_كوس_إعداد": "opendal.config.CosConfig",
    "وبيندال_إعداد_كوفر_إعداد": "opendal.config.KoofrConfig",
    "وبيندال_إعداد_موكا_إعداد": "opendal.config.MokaConfig",
    "وبيندال_إعداد_مونجودب_إعداد": "opendal.config.MongodbConfig",
    "وبيندال_إعداد_ميسقل_إعداد": "opendal.config.MysqlConfig",
    "وبيندال_إعداد_ميمكاتشيد_إعداد": "opendal.config.MemcachedConfig",
    "وبيندال_إعداد_ميموري_إعداد": "opendal.config.MemoryConfig",
    "وبيندال_إعداد_ميني_موكا_إعداد": "opendal.config.MiniMokaConfig",
    "وبيندال_إعداد_هتب_إعداد": "opendal.config.HttpConfig",
    "وبيندال_إعداد_هدفس_ناتيف_إعداد": "opendal.config.HdfsNativeConfig",
    "وبيندال_إعداد_هف_إعداد": "opendal.config.HfConfig",
    "وبيندال_إعداد_وبس_إعداد": "opendal.config.ObsConfig",
    "وبيندال_إعداد_وبيون_إعداد": "opendal.config.UpyunConfig",
    "وبيندال_إعداد_وس_إعداد": "opendal.config.OssConfig",
    "وبيندال_إعداد_ونيدريف_إعداد": "opendal.config.OnedriveConfig",
    "وبيندال_إعداد_ويبداف_إعداد": "opendal.config.WebdavConfig",
    "وبيندال_إعداد_ويبهدفس_إعداد": "opendal.config.WebhdfsConfig",
    "وبيندال_إعداد_يانديكس_ديسك_إعداد": "opendal.config.YandexDiskConfig",
    "وبيندال_إعداد_يبفس_إعداد": "opendal.config.IpfsConfig",
    "وبيندال_إعداد_يبمفس_إعداد": "opendal.config.IpmfsConfig",
    "وبيندال_خيارات_احذف_كوارجس": "opendal.options.DeleteKwargs",
    "وبيندال_خيارات_افتح_كوارجس": "opendal.options.OpenKwargs",
    "وبيندال_خيارات_اقرأ_كوارجس": "opendal.options.ReadKwargs",
    "وبيندال_خيارات_اكتب_كوارجس": "opendal.options.WriteKwargs",
    "وبيندال_خيارات_حالة_كوارجس": "opendal.options.StatKwargs",
    "وبيندال_خيارات_قائمة_كوارجس": "opendal.options.ListKwargs",
}

OPENDAL_CONSTS = {
    "وبيندال_إعداد_TYPE_تشيكينج": "opendal.config.TYPE_CHECKING",
}

IMPORT_MODULES = ['opendal', 'opendal.config', 'opendal.options']
IMPORT_CHECK = r"(?<![\w.])(?:opendal)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENDAL_HELP = [
    "# opendal - مكتبة opendal للغة APL",
]

_OPENDAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opendal_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENDAL_CONSTS:
        return OPENDAL_CONSTS[word]
    if word in OPENDAL_FUNCS:
        return OPENDAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENDAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENDAL_TOKEN.sub(_opendal_replace, text)
