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

**237 عنصراً عربياً** (الدوال: 226، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بومبفيرسيون_إعداد_إنشاء_إنشاء_كونفيجوراتيون` | `bumpversion.config.create.create_configuration` | دالة |
| `بومبفيرسيون_إعداد_إنشاء_جلب_ديفاولتس_فروم_ديست` | `bumpversion.config.create.get_defaults_from_dest` | دالة |
| `بومبفيرسيون_إعداد_تشيك_كورينت_فيرسيون` | `bumpversion.config.check_current_version` | دالة |
| `بومبفيرسيون_إعداد_جلب_كونفيجوراتيون` | `bumpversion.config.get_configuration` | دالة |
| `بومبفيرسيون_إعداد_ضبط_إعداد_ديفاولتس` | `bumpversion.config.set_config_defaults` | دالة |
| `بومبفيرسيون_إعداد_فيليس_اقرأ_إعداد_ملف` | `bumpversion.config.files.read_config_file` | دالة |
| `بومبفيرسيون_إعداد_فيليس_اقرأ_تومل_ملف` | `bumpversion.config.files.read_toml_file` | دالة |
| `بومبفيرسيون_إعداد_فيليس_جد_إعداد_ملف` | `bumpversion.config.files.find_config_file` | دالة |
| `بومبفيرسيون_إعداد_فيليس_جلب_بيب_621_معلومات` | `bumpversion.config.files.get_pep621_info` | دالة |
| `بومبفيرسيون_إعداد_فيليس_حدّث_إعداد_ملف` | `bumpversion.config.files.update_config_file` | دالة |
| `بومبفيرسيون_إعداد_فيليس_ليجاسي_اقرأ_يني_ملف` | `bumpversion.config.files_legacy.read_ini_file` | دالة |
| `بومبفيرسيون_إعداد_فيليس_ليجاسي_حدّث_يني_إعداد_ملف` | `bumpversion.config.files_legacy.update_ini_config_file` | دالة |
| `بومبفيرسيون_إعداد_موديلس_PEP_621_معلومات` | `bumpversion.config.models.PEP621Info` | دالة |
| `بومبفيرسيون_إعداد_موديلس_إعداد` | `bumpversion.config.models.Config` | دالة |
| `بومبفيرسيون_إعداد_موديلس_إعداد_أضف_فيليس` | `bumpversion.config.models.Config.add_files` | دالة |
| `بومبفيرسيون_إعداد_موديلس_إعداد_استثناء_كونفيجوريد_فيليس` | `bumpversion.config.models.Config.exclude_configured_files` | دالة |
| `بومبفيرسيون_إعداد_موديلس_إعداد_فيرسيون_سبيك` | `bumpversion.config.models.Config.version_spec` | دالة |
| `بومبفيرسيون_إعداد_موديلس_إعداد_موديل_بوست_ينيت` | `bumpversion.config.models.Config.model_post_init` | دالة |
| `بومبفيرسيون_إعداد_موديلس_ملف_تشانج` | `bumpversion.config.models.FileChange` | دالة |
| `بومبفيرسيون_إعداد_موديلس_ملف_تشانج_جلب_سيرتش_باتيرن` | `bumpversion.config.models.FileChange.get_search_pattern` | دالة |
| `بومبفيرسيون_إعداد_وتيلس_جلب_كل_جزء_كونفيجس` | `bumpversion.config.utils.get_all_part_configs` | دالة |
| `بومبفيرسيون_إعداد_وتيلس_جلب_كل_ملف_كونفيجس` | `bumpversion.config.utils.get_all_file_configs` | دالة |
| `بومبفيرسيون_إعداد_وتيلس_ريسولف_جلوب_فيليس` | `bumpversion.config.utils.resolve_glob_files` | دالة |
| `بومبفيرسيون_إعداد_وتيلس_ريسولف_ملف_باثس` | `bumpversion.config.utils.resolve_file_paths` | دالة |
| `بومبفيرسيون_الياسيس_الياسيد_جمّع` | `bumpversion.aliases.AliasedGroup` | دالة |
| `بومبفيرسيون_الياسيس_الياسيد_جمّع_جلب_كوماند` | `bumpversion.aliases.AliasedGroup.get_command` | دالة |
| `بومبفيرسيون_الياسيس_الياسيد_جمّع_ريسولف_كوماند` | `bumpversion.aliases.AliasedGroup.resolve_command` | دالة |
| `بومبفيرسيون_اوتوكاست_اوتوكاست_قيمة` | `bumpversion.autocast.autocast_value` | دالة |
| `بومبفيرسيون_اوتوكاست_بوليفي` | `bumpversion.autocast.boolify` | دالة |
| `بومبفيرسيون_اوتوكاست_ليستيفي` | `bumpversion.autocast.listify` | دالة |
| `بومبفيرسيون_اوتوكاست_نونيفي` | `bumpversion.autocast.noneify` | دالة |
| `بومبفيرسيون_بومب_جلب_التالي_فيرسيون` | `bumpversion.bump.get_next_version` | دالة |
| `بومبفيرسيون_بومب_دو_بومب` | `bumpversion.bump.do_bump` | دالة |
| `بومبفيرسيون_بومب_كوميت_اند_تاج` | `bumpversion.bump.commit_and_tag` | دالة |
| `بومبفيرسيون_سكم_جيت_احذف_ريموت_تاج` | `bumpversion.scm.git.delete_remote_tag` | دالة |
| `بومبفيرسيون_سكم_جيت_اسيرت_نونديرتي` | `bumpversion.scm.git.assert_nondirty` | دالة |
| `بومبفيرسيون_سكم_جيت_بوش_ريموت` | `bumpversion.scm.git.push_remote` | دالة |
| `بومبفيرسيون_سكم_جيت_تاج` | `bumpversion.scm.git.tag` | دالة |
| `بومبفيرسيون_سكم_جيت_جيت` | `bumpversion.scm.git.Git` | دالة |
| `بومبفيرسيون_سكم_جيت_جيت_أضف_مسار` | `bumpversion.scm.git.Git.add_path` | دالة |
| `بومبفيرسيون_سكم_جيت_جيت_اسيرت_نونديرتي` | `bumpversion.scm.git.Git.assert_nondirty` | دالة |
| `بومبفيرسيون_سكم_جيت_جيت_جلب_كل_تاجس` | `bumpversion.scm.git.Git.get_all_tags` | دالة |
| `بومبفيرسيون_سكم_جيت_جيت_كوميت` | `bumpversion.scm.git.Git.commit` | دالة |
| `بومبفيرسيون_سكم_جيت_جيت_كوميت_اند_تاج` | `bumpversion.scm.git.Git.commit_and_tag` | دالة |
| `بومبفيرسيون_سكم_جيت_جيت_لاتيست_تاج_معلومات` | `bumpversion.scm.git.Git.latest_tag_info` | دالة |
| `بومبفيرسيون_سكم_جيت_جيت_هل_افيلابل` | `bumpversion.scm.git.Git.is_available` | دالة |
| `بومبفيرسيون_سكم_جيت_حدّث_فهرس` | `bumpversion.scm.git.update_index` | دالة |
| `بومبفيرسيون_سكم_جيت_ريفيسيون_معلومات` | `bumpversion.scm.git.revision_info` | دالة |
| `بومبفيرسيون_سكم_جيت_كوميت_معلومات` | `bumpversion.scm.git.commit_info` | دالة |
| `بومبفيرسيون_سكم_جيت_موفيبل_تاج` | `bumpversion.scm.git.moveable_tag` | دالة |
| `بومبفيرسيون_سكم_جيت_يملك_ريموت` | `bumpversion.scm.git.has_remote` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_إعداد` | `bumpversion.scm.models.SCMConfig` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_إعداد_جلب_فيرسيون_فروم_تاج` | `bumpversion.scm.models.SCMConfig.get_version_from_tag` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_إعداد_فروم_إعداد` | `bumpversion.scm.models.SCMConfig.from_config` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_تول` | `bumpversion.scm.models.SCMTool` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_تول_أضف_مسار` | `bumpversion.scm.models.SCMTool.add_path` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_تول_اسيرت_نونديرتي` | `bumpversion.scm.models.SCMTool.assert_nondirty` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_تول_جلب_كل_تاجس` | `bumpversion.scm.models.SCMTool.get_all_tags` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_تول_كوميت_اند_تاج` | `bumpversion.scm.models.SCMTool.commit_and_tag` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_تول_لاتيست_تاج_معلومات` | `bumpversion.scm.models.SCMTool.latest_tag_info` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_تول_هل_افيلابل` | `bumpversion.scm.models.SCMTool.is_available` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_معلومات` | `bumpversion.scm.models.SCMInfo` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_معلومات_اس_قاموس` | `bumpversion.scm.models.SCMInfo.as_dict` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_معلومات_كوميت_اند_تاج` | `bumpversion.scm.models.SCMInfo.commit_and_tag` | دالة |
| `بومبفيرسيون_سكم_موديلس_SCM_معلومات_مسار_ين_ريبو` | `bumpversion.scm.models.SCMInfo.path_in_repo` | دالة |
| `بومبفيرسيون_سكم_موديلس_افتراضي_SCM_تول` | `bumpversion.scm.models.DefaultSCMTool` | دالة |
| `بومبفيرسيون_سكم_موديلس_افتراضي_SCM_تول_أضف_مسار` | `bumpversion.scm.models.DefaultSCMTool.add_path` | دالة |
| `بومبفيرسيون_سكم_موديلس_افتراضي_SCM_تول_اسيرت_نونديرتي` | `bumpversion.scm.models.DefaultSCMTool.assert_nondirty` | دالة |
| `بومبفيرسيون_سكم_موديلس_افتراضي_SCM_تول_جلب_كل_تاجس` | `bumpversion.scm.models.DefaultSCMTool.get_all_tags` | دالة |
| `بومبفيرسيون_سكم_موديلس_افتراضي_SCM_تول_كوميت_اند_تاج` | `bumpversion.scm.models.DefaultSCMTool.commit_and_tag` | دالة |
| `بومبفيرسيون_سكم_موديلس_افتراضي_SCM_تول_لاتيست_تاج_معلومات` | `bumpversion.scm.models.DefaultSCMTool.latest_tag_info` | دالة |
| `بومبفيرسيون_سكم_موديلس_افتراضي_SCM_تول_هل_افيلابل` | `bumpversion.scm.models.DefaultSCMTool.is_available` | دالة |
| `بومبفيرسيون_سكم_موديلس_لاتيست_تاج_معلومات` | `bumpversion.scm.models.LatestTagInfo` | دالة |
| `بومبفيرسيون_سكم_موديلس_هل_الويد_ديرتي` | `bumpversion.scm.models.is_allowed_dirty` | دالة |
| `بومبفيرسيون_سكم_هج_اسيرت_نونديرتي` | `bumpversion.scm.hg.assert_nondirty` | دالة |
| `بومبفيرسيون_سكم_هج_بارس_كوميت_سجل` | `bumpversion.scm.hg.parse_commit_log` | دالة |
| `بومبفيرسيون_سكم_هج_تاج` | `bumpversion.scm.hg.tag` | دالة |
| `بومبفيرسيون_سكم_هج_كوميت_معلومات` | `bumpversion.scm.hg.commit_info` | دالة |
| `بومبفيرسيون_سكم_هج_ميركوريال` | `bumpversion.scm.hg.Mercurial` | دالة |
| `بومبفيرسيون_سكم_هج_ميركوريال_أضف_مسار` | `bumpversion.scm.hg.Mercurial.add_path` | دالة |
| `بومبفيرسيون_سكم_هج_ميركوريال_اسيرت_نونديرتي` | `bumpversion.scm.hg.Mercurial.assert_nondirty` | دالة |
| `بومبفيرسيون_سكم_هج_ميركوريال_تاج` | `bumpversion.scm.hg.Mercurial.tag` | دالة |
| `بومبفيرسيون_سكم_هج_ميركوريال_جلب_كل_تاجس` | `bumpversion.scm.hg.Mercurial.get_all_tags` | دالة |
| `بومبفيرسيون_سكم_هج_ميركوريال_كوميت` | `bumpversion.scm.hg.Mercurial.commit` | دالة |
| `بومبفيرسيون_سكم_هج_ميركوريال_كوميت_اند_تاج` | `bumpversion.scm.hg.Mercurial.commit_and_tag` | دالة |
| `بومبفيرسيون_سكم_هج_ميركوريال_لاتيست_تاج_معلومات` | `bumpversion.scm.hg.Mercurial.latest_tag_info` | دالة |
| `بومبفيرسيون_سكم_هج_ميركوريال_هل_افيلابل` | `bumpversion.scm.hg.Mercurial.is_available` | دالة |
| `بومبفيرسيون_شو_اوتبوت_افتراضي` | `bumpversion.show.output_default` | دالة |
| `بومبفيرسيون_شو_اوتبوت_جسون` | `bumpversion.show.output_json` | دالة |
| `بومبفيرسيون_شو_اوتبوت_يامل` | `bumpversion.show.output_yaml` | دالة |
| `بومبفيرسيون_شو_دو_شو` | `bumpversion.show.do_show` | دالة |
| `بومبفيرسيون_شو_ريسولف_اسم` | `bumpversion.show.resolve_name` | دالة |
| `بومبفيرسيون_فونكتيونس_قيم_فونكتيون` | `bumpversion.functions.ValuesFunction` | دالة |
| `بومبفيرسيون_فونكتيونس_قيم_فونكتيون_بومب` | `bumpversion.functions.ValuesFunction.bump` | دالة |
| `بومبفيرسيون_فونكتيونس_نوميريك_فونكتيون` | `bumpversion.functions.NumericFunction` | دالة |
| `بومبفيرسيون_فونكتيونس_نوميريك_فونكتيون_بومب` | `bumpversion.functions.NumericFunction.bump` | دالة |
| `بومبفيرسيون_فيرسيونينج_سيرياليزاتيون_بارس_فيرسيون` | `bumpversion.versioning.serialization.parse_version` | دالة |
| `بومبفيرسيون_فيرسيونينج_سيرياليزاتيون_سيرياليز` | `bumpversion.versioning.serialization.serialize` | دالة |
| `بومبفيرسيون_فيرسيونينج_سيرياليزاتيون_مولتيسورت` | `bumpversion.versioning.serialization.multisort` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_جزء_فونكتيون` | `bumpversion.versioning.functions.PartFunction` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_جزء_فونكتيون_بومب` | `bumpversion.versioning.functions.PartFunction.bump` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_جزء_فونكتيون_فاليدات` | `bumpversion.versioning.functions.PartFunction.validate` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_قيم_فونكتيون` | `bumpversion.versioning.functions.ValuesFunction` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_قيم_فونكتيون_بومب` | `bumpversion.versioning.functions.ValuesFunction.bump` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_قيم_فونكتيون_فاليدات` | `bumpversion.versioning.functions.ValuesFunction.validate` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_كال_فير_فونكتيون` | `bumpversion.versioning.functions.CalVerFunction` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_كال_فير_فونكتيون_بومب` | `bumpversion.versioning.functions.CalVerFunction.bump` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_كال_فير_فونكتيون_فاليدات` | `bumpversion.versioning.functions.CalVerFunction.validate` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_نوميريك_فونكتيون` | `bumpversion.versioning.functions.NumericFunction` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_نوميريك_فونكتيون_بومب` | `bumpversion.versioning.functions.NumericFunction.bump` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_نوميريك_فونكتيون_فاليدات` | `bumpversion.versioning.functions.NumericFunction.validate` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_ينديبيندينت_فونكتيون` | `bumpversion.versioning.functions.IndependentFunction` | دالة |
| `بومبفيرسيون_فيرسيونينج_فونكتيونس_ينديبيندينت_فونكتيون_بومب` | `bumpversion.versioning.functions.IndependentFunction.bump` | دالة |
| `بومبفيرسيون_فيرسيونينج_فيرسيون_إعداد_فيرسيون_إعداد` | `bumpversion.versioning.version_config.VersionConfig` | دالة |
| `بومبفيرسيون_فيرسيونينج_فيرسيون_إعداد_فيرسيون_إعداد_بارس` | `bumpversion.versioning.version_config.VersionConfig.parse` | دالة |
| `بومبفيرسيون_فيرسيونينج_فيرسيون_إعداد_فيرسيون_إعداد_سيرياليز` | `bumpversion.versioning.version_config.VersionConfig.serialize` | دالة |
| `بومبفيرسيون_فيرسيونينج_كونفينتيونس_بيب_440_فيرسيون_سبيك` | `bumpversion.versioning.conventions.pep440_version_spec` | دالة |
| `بومبفيرسيون_فيرسيونينج_كونفينتيونس_سيمفير_سبيك` | `bumpversion.versioning.conventions.semver_spec` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون` | `bumpversion.versioning.models.Version` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_بومب` | `bumpversion.versioning.models.Version.bump` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_بومب_إلى` | `bumpversion.versioning.models.Version.bump_to` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_ريكويريد_كومبونينتس` | `bumpversion.versioning.models.Version.required_components` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_سبيك` | `bumpversion.versioning.models.VersionSpec` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_سبيك_إنشاء_فيرسيون` | `bumpversion.versioning.models.VersionSpec.create_version` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_سبيك_جلب_ديبيندينتس` | `bumpversion.versioning.models.VersionSpec.get_dependents` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_قيم` | `bumpversion.versioning.models.Version.values` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_كومبونينت` | `bumpversion.versioning.models.VersionComponent` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_كومبونينت_انسخ` | `bumpversion.versioning.models.VersionComponent.copy` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_كومبونينت_بومب` | `bumpversion.versioning.models.VersionComponent.bump` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_كومبونينت_بومب_إلى` | `bumpversion.versioning.models.VersionComponent.bump_to` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_كومبونينت_سبيك` | `bumpversion.versioning.models.VersionComponentSpec` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_كومبونينت_سبيك_إنشاء_كومبونينت` | `bumpversion.versioning.models.VersionComponentSpec.create_component` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_كومبونينت_سبيك_ضبط_دائماً_ينكريمينت_ويث_كالفير` | `bumpversion.versioning.models.VersionComponentSpec.set_always_increment_with_calver` | دالة |
| `بومبفيرسيون_فيرسيونينج_موديلس_فيرسيون_كومبونينت_نول` | `bumpversion.versioning.models.VersionComponent.null` | دالة |
| `بومبفيرسيون_فيسواليز_بوردير` | `bumpversion.visualize.Border` | دالة |
| `بومبفيرسيون_فيسواليز_صفّي_فيرسيون_أجزاء` | `bumpversion.visualize.filter_version_parts` | دالة |
| `بومبفيرسيون_فيسواليز_فيسواليز` | `bumpversion.visualize.visualize` | دالة |
| `بومبفيرسيون_فيسواليز_كونيكتيون_نص` | `bumpversion.visualize.connection_str` | دالة |
| `بومبفيرسيون_فيسواليز_لابيليد_سطر` | `bumpversion.visualize.labeled_line` | دالة |
| `بومبفيرسيون_فيسواليز_ليد_نص` | `bumpversion.visualize.lead_string` | دالة |
| `بومبفيرسيون_فيليس_بيانات_ملف_وبداتير` | `bumpversion.files.DataFileUpdater` | دالة |
| `بومبفيرسيون_فيليس_بيانات_ملف_وبداتير_حدّث_ملف` | `bumpversion.files.DataFileUpdater.update_file` | دالة |
| `بومبفيرسيون_فيليس_ريسولف_ملف_إعداد` | `bumpversion.files.resolve_file_config` | دالة |
| `بومبفيرسيون_فيليس_سجل_تشانجيس` | `bumpversion.files.log_changes` | دالة |
| `بومبفيرسيون_فيليس_كونفيجوريد_ملف` | `bumpversion.files.ConfiguredFile` | دالة |
| `بومبفيرسيون_فيليس_كونفيجوريد_ملف_اكتب_ملف_كونتينتس` | `bumpversion.files.ConfiguredFile.write_file_contents` | دالة |
| `بومبفيرسيون_فيليس_كونفيجوريد_ملف_جلب_تشانجيد_كونتينتس` | `bumpversion.files.ConfiguredFile.get_changed_contents` | دالة |
| `بومبفيرسيون_فيليس_كونفيجوريد_ملف_جلب_ملف_كونتينتس` | `bumpversion.files.ConfiguredFile.get_file_contents` | دالة |
| `بومبفيرسيون_فيليس_كونفيجوريد_ملف_ماك_ملف_تشانج` | `bumpversion.files.ConfiguredFile.make_file_change` | دالة |
| `بومبفيرسيون_فيليس_ملف_وبداتير` | `bumpversion.files.FileUpdater` | دالة |
| `بومبفيرسيون_فيليس_ملف_وبداتير_حدّث_ملف` | `bumpversion.files.FileUpdater.update_file` | دالة |
| `بومبفيرسيون_فيليس_موديفي_فيليس` | `bumpversion.files.modify_files` | دالة |
| `بومبفيرسيون_فيليس_يحتوي_باتيرن` | `bumpversion.files.contains_pattern` | دالة |
| `بومبفيرسيون_كلي_خيارات_يجنور_ميسينج_فيرسيون_خيار` | `bumpversion.cli_options.ignore_missing_version_option` | دالة |
| `بومبفيرسيون_كلي_خيارات_يجنور_ميسينج_فيليس_خيار` | `bumpversion.cli_options.ignore_missing_files_option` | دالة |
| `بومبفيرسيون_كليك_إعداد_إعداد_خيار` | `bumpversion.click_config.ConfigOption` | دالة |
| `بومبفيرسيون_كليك_إعداد_إعداد_خيار_2` | `bumpversion.click_config.config_option` | دالة |
| `بومبفيرسيون_كليك_إعداد_إعداد_خيار_بروسيس_قيمة` | `bumpversion.click_config.ConfigOption.process_value` | دالة |
| `بومبفيرسيون_كليك_إعداد_جلب_ملف_اسم_فروم_ورل` | `bumpversion.click_config.get_file_name_from_url` | دالة |
| `بومبفيرسيون_كليك_إعداد_دونلود_ورل` | `bumpversion.click_config.download_url` | دالة |
| `بومبفيرسيون_كليك_إعداد_ريسولف_كونف_لوكاتيون` | `bumpversion.click_config.resolve_conf_location` | دالة |
| `بومبفيرسيون_كونتيكست_أساس_كونتيكست` | `bumpversion.context.base_context` | دالة |
| `بومبفيرسيون_كونتيكست_بريفيكسيد_ينفيرون` | `bumpversion.context.prefixed_environ` | دالة |
| `بومبفيرسيون_كونتيكست_جلب_تاريخ_ووقت_معلومات` | `bumpversion.context.get_datetime_info` | دالة |
| `بومبفيرسيون_كونتيكست_جلب_كونتيكست` | `bumpversion.context.get_context` | دالة |
| `بومبفيرسيون_كونتيكست_كالفير_نص_إلى_ريجيكس` | `bumpversion.context.calver_string_to_regex` | دالة |
| `بومبفيرسيون_هوكس_أساس_ينف` | `bumpversion.hooks.base_env` | دالة |
| `بومبفيرسيون_هوكس_جديد_فيرسيون_ينف` | `bumpversion.hooks.new_version_env` | دالة |
| `بومبفيرسيون_هوكس_جلب_بر_كوميت_هوك_ينف` | `bumpversion.hooks.get_pre_commit_hook_env` | دالة |
| `بومبفيرسيون_هوكس_جلب_بوست_كوميت_هوك_ينف` | `bumpversion.hooks.get_post_commit_hook_env` | دالة |
| `بومبفيرسيون_هوكس_جلب_سيتوب_هوك_ينف` | `bumpversion.hooks.get_setup_hook_env` | دالة |
| `بومبفيرسيون_هوكس_سكم_ينف` | `bumpversion.hooks.scm_env` | دالة |
| `بومبفيرسيون_هوكس_شغّل_بر_كوميت_هوكس` | `bumpversion.hooks.run_pre_commit_hooks` | دالة |
| `بومبفيرسيون_هوكس_شغّل_بوست_كوميت_هوكس` | `bumpversion.hooks.run_post_commit_hooks` | دالة |
| `بومبفيرسيون_هوكس_شغّل_سيتوب_هوكس` | `bumpversion.hooks.run_setup_hooks` | دالة |
| `بومبفيرسيون_هوكس_شغّل_كوماند` | `bumpversion.hooks.run_command` | دالة |
| `بومبفيرسيون_هوكس_شغّل_هوكس` | `bumpversion.hooks.run_hooks` | دالة |
| `بومبفيرسيون_هوكس_فورمات_هوكس` | `bumpversion.hooks.format_hooks` | دالة |
| `بومبفيرسيون_هوكس_فيرسيون_ينف` | `bumpversion.hooks.version_env` | دالة |
| `بومبفيرسيون_هوكس_هوك_كونتيكست` | `bumpversion.hooks.hook_context` | دالة |
| `بومبفيرسيون_هوكس_يملك_شيل_سينتاكس` | `bumpversion.hooks.has_shell_syntax` | دالة |
| `بومبفيرسيون_وتيلس_اقرأ_نص_اند_نيولين` | `bumpversion.utils.read_text_and_newline` | دالة |
| `بومبفيرسيون_وتيلس_جد_ريبو_روت` | `bumpversion.utils.find_repo_root` | دالة |
| `بومبفيرسيون_وتيلس_جلب_نيستيد_قيمة` | `bumpversion.utils.get_nested_value` | دالة |
| `بومبفيرسيون_وتيلس_جلب_وفيريديس` | `bumpversion.utils.get_overrides` | دالة |
| `بومبفيرسيون_وتيلس_ريكورسيف_رتّب_قاموس` | `bumpversion.utils.recursive_sort_dict` | دالة |
| `بومبفيرسيون_وتيلس_شغّل_كوماند` | `bumpversion.utils.run_command` | دالة |
| `بومبفيرسيون_وتيلس_ضبط_نيستيد_قيمة` | `bumpversion.utils.set_nested_value` | دالة |
| `بومبفيرسيون_وتيلس_فورمات_اند_ريس_خطأ` | `bumpversion.utils.format_and_raise_error` | دالة |
| `بومبفيرسيون_وتيلس_لابيلس_فور_فورمات` | `bumpversion.utils.labels_for_format` | دالة |
| `بومبفيرسيون_وتيلس_مفتاح_فال_نص` | `bumpversion.utils.key_val_string` | دالة |
| `بومبفيرسيون_وتيلس_هل_سوباث` | `bumpversion.utils.is_subpath` | دالة |
| `بومبفيرسيون_وتيلس_يكستراكت_ريجيكس_أعلام` | `bumpversion.utils.extract_regex_flags` | دالة |
| `بومبفيرسيون_وي_برينت_خطأ` | `bumpversion.ui.print_error` | دالة |
| `بومبفيرسيون_وي_برينت_معلومات` | `bumpversion.ui.print_info` | دالة |
| `بومبفيرسيون_وي_برينت_وارنينج` | `bumpversion.ui.print_warning` | دالة |
| `بومبفيرسيون_وي_جلب_يندينتيد_لوجير` | `bumpversion.ui.get_indented_logger` | دالة |
| `بومبفيرسيون_وي_سيتوب_تسجيل` | `bumpversion.ui.setup_logging` | دالة |
| `بومبفيرسيون_يامل_فرّغ_YAML_دومبيرس` | `bumpversion.yaml_dump.YAMLDumpers` | دالة |
| `بومبفيرسيون_يامل_فرّغ_YAML_دومبيرس_أضف_دومبير` | `bumpversion.yaml_dump.YAMLDumpers.add_dumper` | دالة |
| `بومبفيرسيون_يامل_فرّغ_فرّغ` | `bumpversion.yaml_dump.dump` | دالة |
| `بومبفيرسيون_يامل_فرّغ_فورمات_تاريخ` | `bumpversion.yaml_dump.format_date` | دالة |
| `بومبفيرسيون_يامل_فرّغ_فورمات_تاريخ_ووقت` | `bumpversion.yaml_dump.format_datetime` | دالة |
| `بومبفيرسيون_يامل_فرّغ_فورمات_تسلسل` | `bumpversion.yaml_dump.format_sequence` | دالة |
| `بومبفيرسيون_يامل_فرّغ_فورمات_سكمينفو` | `bumpversion.yaml_dump.format_scminfo` | دالة |
| `بومبفيرسيون_يامل_فرّغ_فورمات_صحيح` | `bumpversion.yaml_dump.format_int` | دالة |
| `بومبفيرسيون_يامل_فرّغ_فورمات_عشري` | `bumpversion.yaml_dump.format_float` | دالة |
| `بومبفيرسيون_يامل_فرّغ_فورمات_قاموس` | `bumpversion.yaml_dump.format_dict` | دالة |
| `بومبفيرسيون_يامل_فرّغ_فورمات_لاشيء` | `bumpversion.yaml_dump.format_none` | دالة |
| `بومبفيرسيون_يامل_فرّغ_فورمات_منطقي` | `bumpversion.yaml_dump.format_bool` | دالة |
| `بومبفيرسيون_يامل_فرّغ_فورمات_نص` | `bumpversion.yaml_dump.format_str` | دالة |
| `بومبفيرسيون_يكسيبتيونس_باد_ينبوت_خطأ` | `bumpversion.exceptions.BadInputError` | دالة |
| `بومبفيرسيون_يكسيبتيونس_بومب_فيرسيون_خطأ` | `bumpversion.exceptions.BumpVersionError` | دالة |
| `بومبفيرسيون_يكسيبتيونس_ديرتي_وركينج_ديريكتوري_خطأ` | `bumpversion.exceptions.DirtyWorkingDirectoryError` | دالة |
| `بومبفيرسيون_يكسيبتيونس_سيجنيد_تاجس_خطأ` | `bumpversion.exceptions.SignedTagsError` | دالة |
| `بومبفيرسيون_يكسيبتيونس_فورماتينج_خطأ` | `bumpversion.exceptions.FormattingError` | دالة |
| `بومبفيرسيون_يكسيبتيونس_فيرسيون_نوت_فاوند_خطأ` | `bumpversion.exceptions.VersionNotFoundError` | دالة |
| `بومبفيرسيون_يكسيبتيونس_كونفيجوراتيون_خطأ` | `bumpversion.exceptions.ConfigurationError` | دالة |
| `بومبفيرسيون_يكسيبتيونس_ميسينج_قيمة_خطأ` | `bumpversion.exceptions.MissingValueError` | دالة |
| `بومبفيرسيون_يكسيبتيونس_هوك_خطأ` | `bumpversion.exceptions.HookError` | دالة |
| `بومبفيرسيون_يكسيبتيونس_ينفاليد_فيرسيون_جزء_خطأ` | `bumpversion.exceptions.InvalidVersionPartError` | دالة |
| `بومبفيرسيون_يندينتيد_لوجير_يندينتيد_لوجير_ادابتير` | `bumpversion.indented_logger.IndentedLoggerAdapter` | دالة |
| `بومبفيرسيون_يندينتيد_لوجير_يندينتيد_لوجير_ادابتير_بروسيس` | `bumpversion.indented_logger.IndentedLoggerAdapter.process` | دالة |
| `بومبفيرسيون_يندينتيد_لوجير_يندينتيد_لوجير_ادابتير_ديدينت` | `bumpversion.indented_logger.IndentedLoggerAdapter.dedent` | دالة |
| `بومبفيرسيون_يندينتيد_لوجير_يندينتيد_لوجير_ادابتير_ريسيت` | `bumpversion.indented_logger.IndentedLoggerAdapter.reset` | دالة |
| `بومبفيرسيون_يندينتيد_لوجير_يندينتيد_لوجير_ادابتير_يندينت` | `bumpversion.indented_logger.IndentedLoggerAdapter.indent` | دالة |
| `بومبفيرسيون_إعداد_TYPE_تشيكينج` | `bumpversion.config.TYPE_CHECKING` | ثابت |
| `بومبفيرسيون_إعداد_فيليس_TYPE_تشيكينج` | `bumpversion.config.files.TYPE_CHECKING` | ثابت |
| `بومبفيرسيون_إعداد_موديلس_TYPE_تشيكينج` | `bumpversion.config.models.TYPE_CHECKING` | ثابت |
| `بومبفيرسيون_إعداد_وتيلس_REPO_ROOT_TOKEN` | `bumpversion.config.utils.REPO_ROOT_TOKEN` | ثابت |
| `بومبفيرسيون_بومب_TYPE_تشيكينج` | `bumpversion.bump.TYPE_CHECKING` | ثابت |
| `بومبفيرسيون_سكم_موديلس_TYPE_تشيكينج` | `bumpversion.scm.models.TYPE_CHECKING` | ثابت |
| `بومبفيرسيون_فيرسيونينج_كونفينتيونس_بيب40_باتيرن` | `bumpversion.versioning.conventions.PEP440_PATTERN` | ثابت |
| `بومبفيرسيون_فيرسيونينج_كونفينتيونس_سيمفير_باتيرن` | `bumpversion.versioning.conventions.SEMVER_PATTERN` | ثابت |
| `بومبفيرسيون_كونتيكست_TYPE_تشيكينج` | `bumpversion.context.TYPE_CHECKING` | ثابت |
| `بومبفيرسيون_هوكس_بريفيكس` | `bumpversion.hooks.PREFIX` | ثابت |
| `بومبفيرسيون_يامل_فرّغ_يندينت` | `bumpversion.yaml_dump.INDENT` | ثابت |
