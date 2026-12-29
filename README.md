Last updated: 2026-12-06

# مكتبة bumpversion للغة APL

مكتبة bumpversion للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bumpversion`.

## التثبيت

```
عمار مكتبة تحميل bumpversion
```

أو من داخل مشروعك:

```apl
استورد bumpversion
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bumpversion`، فلازم تكون متسطبة:

```
pip install bumpversion
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 48، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بومبفيرسيون_فكس_أساس_VCS` | `bumpversion.vcs.BaseVCS` | دالة |
| `بومبفيرسيون_فكس_أساس_VCS_كوميت` | `bumpversion.vcs.BaseVCS.commit` | دالة |
| `بومبفيرسيون_فكس_أساس_VCS_هل_وسابل` | `bumpversion.vcs.BaseVCS.is_usable` | دالة |
| `بومبفيرسيون_فكس_جيت` | `bumpversion.vcs.Git` | دالة |
| `بومبفيرسيون_فكس_جيت_أضف_مسار` | `bumpversion.vcs.Git.add_path` | دالة |
| `بومبفيرسيون_فكس_جيت_اسيرت_نونديرتي` | `bumpversion.vcs.Git.assert_nondirty` | دالة |
| `بومبفيرسيون_فكس_جيت_تاج` | `bumpversion.vcs.Git.tag` | دالة |
| `بومبفيرسيون_فكس_جيت_لاتيست_تاج_معلومات` | `bumpversion.vcs.Git.latest_tag_info` | دالة |
| `بومبفيرسيون_فكس_ميركوريال` | `bumpversion.vcs.Mercurial` | دالة |
| `بومبفيرسيون_فكس_ميركوريال_أضف_مسار` | `bumpversion.vcs.Mercurial.add_path` | دالة |
| `بومبفيرسيون_فكس_ميركوريال_اسيرت_نونديرتي` | `bumpversion.vcs.Mercurial.assert_nondirty` | دالة |
| `بومبفيرسيون_فكس_ميركوريال_تاج` | `bumpversion.vcs.Mercurial.tag` | دالة |
| `بومبفيرسيون_فكس_ميركوريال_لاتيست_تاج_معلومات` | `bumpversion.vcs.Mercurial.latest_tag_info` | دالة |
| `بومبفيرسيون_فونكتيونس_قيم_فونكتيون` | `bumpversion.functions.ValuesFunction` | دالة |
| `بومبفيرسيون_فونكتيونس_قيم_فونكتيون_بومب` | `bumpversion.functions.ValuesFunction.bump` | دالة |
| `بومبفيرسيون_فونكتيونس_نوميريك_فونكتيون` | `bumpversion.functions.NumericFunction` | دالة |
| `بومبفيرسيون_فونكتيونس_نوميريك_فونكتيون_بومب` | `bumpversion.functions.NumericFunction.bump` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_جزء_كونفيجوراتيون` | `bumpversion.version_part.PartConfiguration` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_جزء_كونفيجوراتيون_بومب` | `bumpversion.version_part.PartConfiguration.bump` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_فيرسيون` | `bumpversion.version_part.Version` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_فيرسيون_إعداد` | `bumpversion.version_part.VersionConfig` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_فيرسيون_إعداد_بارس` | `bumpversion.version_part.VersionConfig.parse` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_فيرسيون_إعداد_سيرياليز` | `bumpversion.version_part.VersionConfig.serialize` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_فيرسيون_إعداد_وردير` | `bumpversion.version_part.VersionConfig.order` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_فيرسيون_بومب` | `bumpversion.version_part.Version.bump` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_فيرسيون_جزء` | `bumpversion.version_part.VersionPart` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_فيرسيون_جزء_انسخ` | `bumpversion.version_part.VersionPart.copy` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_فيرسيون_جزء_بومب` | `bumpversion.version_part.VersionPart.bump` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_فيرسيون_جزء_نول` | `bumpversion.version_part.VersionPart.null` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_فيرسيون_جزء_هل_وبتيونال` | `bumpversion.version_part.VersionPart.is_optional` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_كونفيجوريد_فيرسيون_جزء_كونفيجوراتيون` | `bumpversion.version_part.ConfiguredVersionPartConfiguration` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_لابيلس_فور_فورمات` | `bumpversion.version_part.labels_for_format` | دالة |
| `بومبفيرسيون_فيرسيون_جزء_نوميريك_فيرسيون_جزء_كونفيجوراتيون` | `bumpversion.version_part.NumericVersionPartConfiguration` | دالة |
| `بومبفيرسيون_كلي_قسّم_ارجس_ين_وبتيونال_اند_بوسيتيونال` | `bumpversion.cli.split_args_in_optional_and_positional` | دالة |
| `بومبفيرسيون_كلي_مين` | `bumpversion.cli.main` | دالة |
| `بومبفيرسيون_وتيلس_بريفيكسيد_ينفيرون` | `bumpversion.utils.prefixed_environ` | دالة |
| `بومبفيرسيون_وتيلس_تجاهل_افتراضي_يف_سبيسيفيد_ألحق_اكتيون` | `bumpversion.utils.DiscardDefaultIfSpecifiedAppendAction` | دالة |
| `بومبفيرسيون_وتيلس_كونفيجوريد_ملف` | `bumpversion.utils.ConfiguredFile` | دالة |
| `بومبفيرسيون_وتيلس_كونفيجوريد_ملف_ريبلاك` | `bumpversion.utils.ConfiguredFile.replace` | دالة |
| `بومبفيرسيون_وتيلس_كونفيجوريد_ملف_شاولد_يحتوي_فيرسيون` | `bumpversion.utils.ConfiguredFile.should_contain_version` | دالة |
| `بومبفيرسيون_وتيلس_كونفيجوريد_ملف_يحتوي` | `bumpversion.utils.ConfiguredFile.contains` | دالة |
| `بومبفيرسيون_وتيلس_كيفالويسترينج` | `bumpversion.utils.keyvaluestring` | دالة |
| `بومبفيرسيون_يكسيبتيونس_بومب_فيرسيون_استثناء` | `bumpversion.exceptions.BumpVersionException` | دالة |
| `بومبفيرسيون_يكسيبتيونس_فيرسيون_نوت_فاوند_استثناء` | `bumpversion.exceptions.VersionNotFoundException` | دالة |
| `بومبفيرسيون_يكسيبتيونس_ميركوريال_دويس_نوت_سوبورت_سيجنيد_تاجس_استثناء` | `bumpversion.exceptions.MercurialDoesNotSupportSignedTagsException` | دالة |
| `بومبفيرسيون_يكسيبتيونس_ميسينج_قيمة_فور_سيرياليزاتيون_استثناء` | `bumpversion.exceptions.MissingValueForSerializationException` | دالة |
| `بومبفيرسيون_يكسيبتيونس_وركينج_ديريكتوري_هل_ديرتي_استثناء` | `bumpversion.exceptions.WorkingDirectoryIsDirtyException` | دالة |
| `بومبفيرسيون_يكسيبتيونس_ينكومبليت_فيرسيون_ريبريسينتاتيون_استثناء` | `bumpversion.exceptions.IncompleteVersionRepresentationException` | دالة |
| `بومبفيرسيون_كلي_ديسكريبتيون` | `bumpversion.cli.DESCRIPTION` | ثابت |
