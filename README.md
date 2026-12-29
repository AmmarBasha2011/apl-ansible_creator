Last updated: 2026-12-08

# مكتبة ansible_creator للغة APL

مكتبة ansible_creator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ansible_creator`.

## التثبيت

```
عمار مكتبة تحميل ansible_creator
```

أو من داخل مشروعك:

```apl
استورد ansible_creator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ansible_creator`، فلازم تكون متسطبة:

```
pip install ansible-creator
```

## الكلمات اللي بتضيفها

**128 عنصراً عربياً** (الدوال: 88، الثوابت: 40).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `انسيبل_كريتور_أنواع_EE_إعداد` | `ansible_creator.types.EEConfig` | دالة |
| `انسيبل_كريتور_أنواع_EE_إعداد_إلى_ستشيما` | `ansible_creator.types.EEConfig.to_schema` | دالة |
| `انسيبل_كريتور_أنواع_EE_إعداد_فروم_قاموس` | `ansible_creator.types.EEConfig.from_dict` | دالة |
| `انسيبل_كريتور_أنواع_EE_كوليكتيون` | `ansible_creator.types.EECollection` | دالة |
| `انسيبل_كريتور_أنواع_EE_كوليكتيون_إلى_ستشيما` | `ansible_creator.types.EECollection.to_schema` | دالة |
| `انسيبل_كريتور_أنواع_EE_كوليكتيون_اس_قاموس` | `ansible_creator.types.EECollection.as_dict` | دالة |
| `انسيبل_كريتور_أنواع_EE_كوليكتيون_فروم_قاموس` | `ansible_creator.types.EECollection.from_dict` | دالة |
| `انسيبل_كريتور_أنواع_تيمبلات_بيانات` | `ansible_creator.types.TemplateData` | دالة |
| `انسيبل_كريتور_أنواع_جالاكسي_سيرفير` | `ansible_creator.types.GalaxyServer` | دالة |
| `انسيبل_كريتور_أنواع_جالاكسي_سيرفير_إلى_ستشيما` | `ansible_creator.types.GalaxyServer.to_schema` | دالة |
| `انسيبل_كريتور_أنواع_جالاكسي_سيرفير_اس_قاموس` | `ansible_creator.types.GalaxyServer.as_dict` | دالة |
| `انسيبل_كريتور_أنواع_جالاكسي_سيرفير_فروم_قاموس` | `ansible_creator.types.GalaxyServer.from_dict` | دالة |
| `انسيبل_كريتور_أنواع_سكم_سيرفير` | `ansible_creator.types.ScmServer` | دالة |
| `انسيبل_كريتور_أنواع_سكم_سيرفير_إلى_ستشيما` | `ansible_creator.types.ScmServer.to_schema` | دالة |
| `انسيبل_كريتور_أنواع_سكم_سيرفير_اس_قاموس` | `ansible_creator.types.ScmServer.as_dict` | دالة |
| `انسيبل_كريتور_أنواع_سكم_سيرفير_فروم_قاموس` | `ansible_creator.types.ScmServer.from_dict` | دالة |
| `انسيبل_كريتور_أنواع_فاليدات_ساورك_ورل` | `ansible_creator.types.validate_source_url` | دالة |
| `انسيبل_كريتور_أنواع_فاليدات_كوليكتيون_اسم` | `ansible_creator.types.validate_collection_name` | دالة |
| `انسيبل_كريتور_أنواع_فاليدات_كوليكتيون_نوع` | `ansible_creator.types.validate_collection_type` | دالة |
| `انسيبل_كريتور_أنواع_وفيسيال_EE_يماج` | `ansible_creator.types.OfficialEEImage` | دالة |
| `انسيبل_كريتور_إعداد_إعداد` | `ansible_creator.config.Config` | دالة |
| `انسيبل_كريتور_ابي_V1` | `ansible_creator.api.V1` | دالة |
| `انسيبل_كريتور_ابي_V1_بويلد_كوماند` | `ansible_creator.api.V1.build_command` | دالة |
| `انسيبل_كريتور_ابي_V1_ستشيما` | `ansible_creator.api.V1.schema` | دالة |
| `انسيبل_كريتور_ابي_V1_ستشيما_فور` | `ansible_creator.api.V1.schema_for` | دالة |
| `انسيبل_كريتور_ابي_V1_شغّل` | `ansible_creator.api.V1.run` | دالة |
| `انسيبل_كريتور_ابي_كريتور_نتيجة` | `ansible_creator.api.CreatorResult` | دالة |
| `انسيبل_كريتور_ارج_بارسير_بارسير` | `ansible_creator.arg_parser.Parser` | دالة |
| `انسيبل_كريتور_ارج_بارسير_بارسير_بارس_ارجس` | `ansible_creator.arg_parser.Parser.parse_args` | دالة |
| `انسيبل_كريتور_ارج_بارسير_بارسير_بويلد_بارسير` | `ansible_creator.arg_parser.Parser.build_parser` | دالة |
| `انسيبل_كريتور_ارج_بارسير_بارسير_هاندل_ديبريكاتيونس` | `ansible_creator.arg_parser.Parser.handle_deprecations` | دالة |
| `انسيبل_كريتور_اوتبوت_اوتبوت` | `ansible_creator.output.Output` | دالة |
| `انسيبل_كريتور_اوتبوت_اوتبوت_خطأ` | `ansible_creator.output.Output.error` | دالة |
| `انسيبل_كريتور_اوتبوت_اوتبوت_ديبوج` | `ansible_creator.output.Output.debug` | دالة |
| `انسيبل_كريتور_اوتبوت_اوتبوت_سجل` | `ansible_creator.output.Output.log` | دالة |
| `انسيبل_كريتور_اوتبوت_اوتبوت_كريتيكال` | `ansible_creator.output.Output.critical` | دالة |
| `انسيبل_كريتور_اوتبوت_اوتبوت_معلومات` | `ansible_creator.output.Output.info` | دالة |
| `انسيبل_كريتور_اوتبوت_اوتبوت_نوت` | `ansible_creator.output.Output.note` | دالة |
| `انسيبل_كريتور_اوتبوت_اوتبوت_هينت` | `ansible_creator.output.Output.hint` | دالة |
| `انسيبل_كريتور_اوتبوت_اوتبوت_وارنينج` | `ansible_creator.output.Output.warning` | دالة |
| `انسيبل_كريتور_اوتبوت_راوند_هالف_وب` | `ansible_creator.output.round_half_up` | دالة |
| `انسيبل_كريتور_اوتبوت_كولور` | `ansible_creator.output.Color` | دالة |
| `انسيبل_كريتور_اوتبوت_كونسول_ويدث` | `ansible_creator.output.console_width` | دالة |
| `انسيبل_كريتور_اوتبوت_ليفيل` | `ansible_creator.output.Level` | دالة |
| `انسيبل_كريتور_اوتبوت_ليفيل_الأطول_فورماتيد` | `ansible_creator.output.Level.longest_formatted` | دالة |
| `انسيبل_كريتور_اوتبوت_مسج` | `ansible_creator.output.Msg` | دالة |
| `انسيبل_كريتور_اوتبوت_مسج_إلى_أسطر` | `ansible_creator.output.Msg.to_lines` | دالة |
| `انسيبل_كريتور_تيمبلار_تيمبلار` | `ansible_creator.templar.Templar` | دالة |
| `انسيبل_كريتور_تيمبلار_تيمبلار_ريندير_فروم_كونتينت` | `ansible_creator.templar.Templar.render_from_content` | دالة |
| `انسيبل_كريتور_ستشيما_اس_قاموس` | `ansible_creator.schema.as_dict` | دالة |
| `انسيبل_كريتور_ستشيما_فور_كوماند` | `ansible_creator.schema.for_command` | دالة |
| `انسيبل_كريتور_سوبكوماندس_أضف_أضف` | `ansible_creator.subcommands.add.Add` | دالة |
| `انسيبل_كريتور_سوبكوماندس_أضف_أضف_حدّث_جالاكسي_ديبيندينسي` | `ansible_creator.subcommands.add.Add.update_galaxy_dependency` | دالة |
| `انسيبل_كريتور_سوبكوماندس_أضف_أضف_رول_جالاكسي` | `ansible_creator.subcommands.add.Add.role_galaxy` | دالة |
| `انسيبل_كريتور_سوبكوماندس_أضف_أضف_شغّل` | `ansible_creator.subcommands.add.Add.run` | دالة |
| `انسيبل_كريتور_سوبكوماندس_أضف_أضف_فريد_اسم_ين_ديفيل` | `ansible_creator.subcommands.add.Add.unique_name_in_devfile` | دالة |
| `انسيبل_كريتور_سوبكوماندس_ستشيما_ستشيما` | `ansible_creator.subcommands.schema.Schema` | دالة |
| `انسيبل_كريتور_سوبكوماندس_ستشيما_ستشيما_شغّل` | `ansible_creator.subcommands.schema.Schema.run` | دالة |
| `انسيبل_كريتور_سوبكوماندس_ينيت_ينيت` | `ansible_creator.subcommands.init.Init` | دالة |
| `انسيبل_كريتور_سوبكوماندس_ينيت_ينيت_شغّل` | `ansible_creator.subcommands.init.Init.run` | دالة |
| `انسيبل_كريتور_سوبكوماندس_ينيت_ينيت_فريد_اسم_ين_ديفيل` | `ansible_creator.subcommands.init.Init.unique_name_in_devfile` | دالة |
| `انسيبل_كريتور_سوبكوماندس_ينيت_ينيت_ينيت_يكسيستس` | `ansible_creator.subcommands.init.Init.init_exists` | دالة |
| `انسيبل_كريتور_كلي_كلي` | `ansible_creator.cli.Cli` | دالة |
| `انسيبل_كريتور_كلي_كلي_بارس_ارجس` | `ansible_creator.cli.Cli.parse_args` | دالة |
| `انسيبل_كريتور_كلي_كلي_بروسيس_بيندينج_لوجس` | `ansible_creator.cli.Cli.process_pending_logs` | دالة |
| `انسيبل_كريتور_كلي_كلي_شغّل` | `ansible_creator.cli.Cli.run` | دالة |
| `انسيبل_كريتور_كلي_كلي_ينيت_اوتبوت` | `ansible_creator.cli.Cli.init_output` | دالة |
| `انسيبل_كريتور_كلي_مين` | `ansible_creator.cli.main` | دالة |
| `انسيبل_كريتور_وتيلس_اسك_يس_نو` | `ansible_creator.utils.ask_yes_no` | دالة |
| `انسيبل_كريتور_وتيلس_تيرم_فيتوريس` | `ansible_creator.utils.TermFeatures` | دالة |
| `انسيبل_كريتور_وتيلس_تيرم_فيتوريس_أي_ينابليد` | `ansible_creator.utils.TermFeatures.any_enabled` | دالة |
| `انسيبل_كريتور_وتيلس_ديستيناتيون_ملف` | `ansible_creator.utils.DestinationFile` | دالة |
| `انسيبل_كريتور_وتيلس_ديستيناتيون_ملف_احذف_يكسيستينج` | `ansible_creator.utils.DestinationFile.remove_existing` | دالة |
| `انسيبل_كريتور_وتيلس_ديستيناتيون_ملف_ضبط_كونتينت` | `ansible_creator.utils.DestinationFile.set_content` | دالة |
| `انسيبل_كريتور_وتيلس_ديستيناتيون_ملف_كونفليكت` | `ansible_creator.utils.DestinationFile.conflict` | دالة |
| `انسيبل_كريتور_وتيلس_ديستيناتيون_ملف_نيدس_اكتب` | `ansible_creator.utils.DestinationFile.needs_write` | دالة |
| `انسيبل_كريتور_وتيلس_صفّي_ي_سي_باثس_فور_سكم` | `ansible_creator.utils.filter_ee_ci_paths_for_scm` | دالة |
| `انسيبل_كريتور_وتيلس_كوبير` | `ansible_creator.utils.Copier` | دالة |
| `انسيبل_كريتور_وتيلس_كوبير_انسخ_كونتينيرس` | `ansible_creator.utils.Copier.copy_containers` | دالة |
| `انسيبل_كريتور_وتيلس_ملف_قائمة` | `ansible_creator.utils.FileList` | دالة |
| `انسيبل_كريتور_وتيلس_ملف_قائمة_يملك_كونفليكتس` | `ansible_creator.utils.FileList.has_conflicts` | دالة |
| `انسيبل_كريتور_وتيلس_هل_جيتلاب_سي_مسار` | `ansible_creator.utils.is_gitlab_ci_path` | دالة |
| `انسيبل_كريتور_وتيلس_هل_جيثوب_سي_مسار` | `ansible_creator.utils.is_github_ci_path` | دالة |
| `انسيبل_كريتور_وتيلس_والكير` | `ansible_creator.utils.Walker` | دالة |
| `انسيبل_كريتور_وتيلس_والكير_كوليكت_باثس` | `ansible_creator.utils.Walker.collect_paths` | دالة |
| `انسيبل_كريتور_وتيلس_والكير_يتش_وبج` | `ansible_creator.utils.Walker.each_obj` | دالة |
| `انسيبل_كريتور_وتيلس_يكسباند_مسار` | `ansible_creator.utils.expand_path` | دالة |
| `انسيبل_كريتور_يكسيبتيونس_كريتور_خطأ` | `ansible_creator.exceptions.CreatorError` | دالة |
| `انسيبل_كريتور_أنواع_DE_BASE_IMAGE` | `ansible_creator.types.DE_BASE_IMAGE` | ثابت |
| `انسيبل_كريتور_أنواع_TYPE_تشيكينج` | `ansible_creator.types.TYPE_CHECKING` | ثابت |
| `انسيبل_كريتور_أنواع_افتراضي_BASE_IMAGE` | `ansible_creator.types.DEFAULT_BASE_IMAGE` | ثابت |
| `انسيبل_كريتور_أنواع_افتراضي_EE_FILE_NAME` | `ansible_creator.types.DEFAULT_EE_FILE_NAME` | ثابت |
| `انسيبل_كريتور_أنواع_افتراضي_بيثون_PATH` | `ansible_creator.types.DEFAULT_PYTHON_PATH` | ثابت |
| `انسيبل_كريتور_أنواع_افتراضي_ريجيستري` | `ansible_creator.types.DEFAULT_REGISTRY` | ثابت |
| `انسيبل_كريتور_إعداد_TYPE_تشيكينج` | `ansible_creator.config.TYPE_CHECKING` | ثابت |
| `انسيبل_كريتور_ارج_بارسير_HAS_ارجكومبليت` | `ansible_creator.arg_parser.HAS_ARGCOMPLETE` | ثابت |
| `انسيبل_كريتور_ارج_بارسير_MAX_كوليكتيون_NAME_LEN` | `ansible_creator.arg_parser.MAX_COLLECTION_NAME_LEN` | ثابت |
| `انسيبل_كريتور_ارج_بارسير_MIN_كوليكتيون_NAME_LEN` | `ansible_creator.arg_parser.MIN_COLLECTION_NAME_LEN` | ثابت |
| `انسيبل_كريتور_ارج_بارسير_TYPE_تشيكينج` | `ansible_creator.arg_parser.TYPE_CHECKING` | ثابت |
| `انسيبل_كريتور_اوتبوت_TYPE_تشيكينج` | `ansible_creator.output.TYPE_CHECKING` | ثابت |
| `انسيبل_كريتور_اوتبوت_جولدين_RATIO` | `ansible_creator.output.GOLDEN_RATIO` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_BLACK` | `ansible_creator.output.Color.BLACK` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_BLUE` | `ansible_creator.output.Color.BLUE` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_CYAN` | `ansible_creator.output.Color.CYAN` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_END` | `ansible_creator.output.Color.END` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_GREEN` | `ansible_creator.output.Color.GREEN` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_GREY` | `ansible_creator.output.Color.GREY` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_RED` | `ansible_creator.output.Color.RED` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_WHITE` | `ansible_creator.output.Color.WHITE` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_بريغت_BLUE` | `ansible_creator.output.Color.BRIGHT_BLUE` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_بريغت_CYAN` | `ansible_creator.output.Color.BRIGHT_CYAN` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_بريغت_GREEN` | `ansible_creator.output.Color.BRIGHT_GREEN` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_بريغت_RED` | `ansible_creator.output.Color.BRIGHT_RED` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_بريغت_WHITE` | `ansible_creator.output.Color.BRIGHT_WHITE` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_بريغت_ماجينتا` | `ansible_creator.output.Color.BRIGHT_MAGENTA` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_بريغت_يلو` | `ansible_creator.output.Color.BRIGHT_YELLOW` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_ماجينتا` | `ansible_creator.output.Color.MAGENTA` | ثابت |
| `انسيبل_كريتور_اوتبوت_كولور_يلو` | `ansible_creator.output.Color.YELLOW` | ثابت |
| `انسيبل_كريتور_بوندليس_ريساورك_باكاج` | `ansible_creator.bundles.RESOURCE_PACKAGE` | ثابت |
| `انسيبل_كريتور_تيمبلار_HAS_جينجا2` | `ansible_creator.templar.HAS_JINJA2` | ثابت |
| `انسيبل_كريتور_تيمبلار_TYPE_تشيكينج` | `ansible_creator.templar.TYPE_CHECKING` | ثابت |
| `انسيبل_كريتور_سوبكوماندس_أضف_TYPE_تشيكينج` | `ansible_creator.subcommands.add.TYPE_CHECKING` | ثابت |
| `انسيبل_كريتور_سوبكوماندس_أضف_انسيبل_UTILS` | `ansible_creator.subcommands.add.ANSIBLE_UTILS` | ثابت |
| `انسيبل_كريتور_سوبكوماندس_أضف_جالاكسي_YML` | `ansible_creator.subcommands.add.GALAXY_YML` | ثابت |
| `انسيبل_كريتور_سوبكوماندس_ستشيما_TYPE_تشيكينج` | `ansible_creator.subcommands.schema.TYPE_CHECKING` | ثابت |
| `انسيبل_كريتور_سوبكوماندس_ينيت_TYPE_تشيكينج` | `ansible_creator.subcommands.init.TYPE_CHECKING` | ثابت |
| `انسيبل_كريتور_كونستانتس_MIN_كوليكتيون_NAME_LEN` | `ansible_creator.constants.MIN_COLLECTION_NAME_LEN` | ثابت |
| `انسيبل_كريتور_وتيلس_TYPE_تشيكينج` | `ansible_creator.utils.TYPE_CHECKING` | ثابت |
