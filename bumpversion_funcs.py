"""مولّد تلقائياً — مكتبة bumpversion لـ APL.

مكتبة bumpversion — مكتبة bumpversion للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bumpversion، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BUMPVERSION_FUNCS = {
    "بومبفيرسيون_فكس_أساس_VCS": "bumpversion.vcs.BaseVCS",
    "بومبفيرسيون_فكس_أساس_VCS_كوميت": "bumpversion.vcs.BaseVCS.commit",
    "بومبفيرسيون_فكس_أساس_VCS_هل_وسابل": "bumpversion.vcs.BaseVCS.is_usable",
    "بومبفيرسيون_فكس_جيت": "bumpversion.vcs.Git",
    "بومبفيرسيون_فكس_جيت_أضف_مسار": "bumpversion.vcs.Git.add_path",
    "بومبفيرسيون_فكس_جيت_اسيرت_نونديرتي": "bumpversion.vcs.Git.assert_nondirty",
    "بومبفيرسيون_فكس_جيت_تاج": "bumpversion.vcs.Git.tag",
    "بومبفيرسيون_فكس_جيت_لاتيست_تاج_معلومات": "bumpversion.vcs.Git.latest_tag_info",
    "بومبفيرسيون_فكس_ميركوريال": "bumpversion.vcs.Mercurial",
    "بومبفيرسيون_فكس_ميركوريال_أضف_مسار": "bumpversion.vcs.Mercurial.add_path",
    "بومبفيرسيون_فكس_ميركوريال_اسيرت_نونديرتي": "bumpversion.vcs.Mercurial.assert_nondirty",
    "بومبفيرسيون_فكس_ميركوريال_تاج": "bumpversion.vcs.Mercurial.tag",
    "بومبفيرسيون_فكس_ميركوريال_لاتيست_تاج_معلومات": "bumpversion.vcs.Mercurial.latest_tag_info",
    "بومبفيرسيون_فونكتيونس_قيم_فونكتيون": "bumpversion.functions.ValuesFunction",
    "بومبفيرسيون_فونكتيونس_قيم_فونكتيون_بومب": "bumpversion.functions.ValuesFunction.bump",
    "بومبفيرسيون_فونكتيونس_نوميريك_فونكتيون": "bumpversion.functions.NumericFunction",
    "بومبفيرسيون_فونكتيونس_نوميريك_فونكتيون_بومب": "bumpversion.functions.NumericFunction.bump",
    "بومبفيرسيون_فيرسيون_جزء_جزء_كونفيجوراتيون": "bumpversion.version_part.PartConfiguration",
    "بومبفيرسيون_فيرسيون_جزء_جزء_كونفيجوراتيون_بومب": "bumpversion.version_part.PartConfiguration.bump",
    "بومبفيرسيون_فيرسيون_جزء_فيرسيون": "bumpversion.version_part.Version",
    "بومبفيرسيون_فيرسيون_جزء_فيرسيون_إعداد": "bumpversion.version_part.VersionConfig",
    "بومبفيرسيون_فيرسيون_جزء_فيرسيون_إعداد_بارس": "bumpversion.version_part.VersionConfig.parse",
    "بومبفيرسيون_فيرسيون_جزء_فيرسيون_إعداد_سيرياليز": "bumpversion.version_part.VersionConfig.serialize",
    "بومبفيرسيون_فيرسيون_جزء_فيرسيون_إعداد_وردير": "bumpversion.version_part.VersionConfig.order",
    "بومبفيرسيون_فيرسيون_جزء_فيرسيون_بومب": "bumpversion.version_part.Version.bump",
    "بومبفيرسيون_فيرسيون_جزء_فيرسيون_جزء": "bumpversion.version_part.VersionPart",
    "بومبفيرسيون_فيرسيون_جزء_فيرسيون_جزء_انسخ": "bumpversion.version_part.VersionPart.copy",
    "بومبفيرسيون_فيرسيون_جزء_فيرسيون_جزء_بومب": "bumpversion.version_part.VersionPart.bump",
    "بومبفيرسيون_فيرسيون_جزء_فيرسيون_جزء_نول": "bumpversion.version_part.VersionPart.null",
    "بومبفيرسيون_فيرسيون_جزء_فيرسيون_جزء_هل_وبتيونال": "bumpversion.version_part.VersionPart.is_optional",
    "بومبفيرسيون_فيرسيون_جزء_كونفيجوريد_فيرسيون_جزء_كونفيجوراتيون": "bumpversion.version_part.ConfiguredVersionPartConfiguration",
    "بومبفيرسيون_فيرسيون_جزء_لابيلس_فور_فورمات": "bumpversion.version_part.labels_for_format",
    "بومبفيرسيون_فيرسيون_جزء_نوميريك_فيرسيون_جزء_كونفيجوراتيون": "bumpversion.version_part.NumericVersionPartConfiguration",
    "بومبفيرسيون_كلي_قسّم_ارجس_ين_وبتيونال_اند_بوسيتيونال": "bumpversion.cli.split_args_in_optional_and_positional",
    "بومبفيرسيون_كلي_مين": "bumpversion.cli.main",
    "بومبفيرسيون_وتيلس_بريفيكسيد_ينفيرون": "bumpversion.utils.prefixed_environ",
    "بومبفيرسيون_وتيلس_تجاهل_افتراضي_يف_سبيسيفيد_ألحق_اكتيون": "bumpversion.utils.DiscardDefaultIfSpecifiedAppendAction",
    "بومبفيرسيون_وتيلس_كونفيجوريد_ملف": "bumpversion.utils.ConfiguredFile",
    "بومبفيرسيون_وتيلس_كونفيجوريد_ملف_ريبلاك": "bumpversion.utils.ConfiguredFile.replace",
    "بومبفيرسيون_وتيلس_كونفيجوريد_ملف_شاولد_يحتوي_فيرسيون": "bumpversion.utils.ConfiguredFile.should_contain_version",
    "بومبفيرسيون_وتيلس_كونفيجوريد_ملف_يحتوي": "bumpversion.utils.ConfiguredFile.contains",
    "بومبفيرسيون_وتيلس_كيفالويسترينج": "bumpversion.utils.keyvaluestring",
    "بومبفيرسيون_يكسيبتيونس_بومب_فيرسيون_استثناء": "bumpversion.exceptions.BumpVersionException",
    "بومبفيرسيون_يكسيبتيونس_فيرسيون_نوت_فاوند_استثناء": "bumpversion.exceptions.VersionNotFoundException",
    "بومبفيرسيون_يكسيبتيونس_ميركوريال_دويس_نوت_سوبورت_سيجنيد_تاجس_استثناء": "bumpversion.exceptions.MercurialDoesNotSupportSignedTagsException",
    "بومبفيرسيون_يكسيبتيونس_ميسينج_قيمة_فور_سيرياليزاتيون_استثناء": "bumpversion.exceptions.MissingValueForSerializationException",
    "بومبفيرسيون_يكسيبتيونس_وركينج_ديريكتوري_هل_ديرتي_استثناء": "bumpversion.exceptions.WorkingDirectoryIsDirtyException",
    "بومبفيرسيون_يكسيبتيونس_ينكومبليت_فيرسيون_ريبريسينتاتيون_استثناء": "bumpversion.exceptions.IncompleteVersionRepresentationException",
}

BUMPVERSION_CONSTS = {
    "بومبفيرسيون_كلي_ديسكريبتيون": "bumpversion.cli.DESCRIPTION",
}

IMPORT_MODULES = ['bumpversion', 'bumpversion.cli', 'bumpversion.exceptions', 'bumpversion.functions', 'bumpversion.utils', 'bumpversion.vcs', 'bumpversion.version_part']
IMPORT_CHECK = r"(?<![\w.])(?:bumpversion)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BUMPVERSION_HELP = [
    "# bumpversion - مكتبة bumpversion — مكتبة bumpversion للغة APL للغة APL",
]

_BUMPVERSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bumpversion_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BUMPVERSION_CONSTS:
        return BUMPVERSION_CONSTS[word]
    if word in BUMPVERSION_FUNCS:
        return BUMPVERSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BUMPVERSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BUMPVERSION_TOKEN.sub(_bumpversion_replace, text)
