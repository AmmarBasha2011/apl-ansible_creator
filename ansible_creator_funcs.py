"""مولّد تلقائياً — مكتبة ansible_creator لـ APL.

مكتبة ansible_creator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ansible_creator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANSIBLE_CREATOR_FUNCS = {
    "انسيبل_كريتور_أنواع_EE_إعداد": "ansible_creator.types.EEConfig",
    "انسيبل_كريتور_أنواع_EE_إعداد_إلى_ستشيما": "ansible_creator.types.EEConfig.to_schema",
    "انسيبل_كريتور_أنواع_EE_إعداد_فروم_قاموس": "ansible_creator.types.EEConfig.from_dict",
    "انسيبل_كريتور_أنواع_EE_كوليكتيون": "ansible_creator.types.EECollection",
    "انسيبل_كريتور_أنواع_EE_كوليكتيون_إلى_ستشيما": "ansible_creator.types.EECollection.to_schema",
    "انسيبل_كريتور_أنواع_EE_كوليكتيون_اس_قاموس": "ansible_creator.types.EECollection.as_dict",
    "انسيبل_كريتور_أنواع_EE_كوليكتيون_فروم_قاموس": "ansible_creator.types.EECollection.from_dict",
    "انسيبل_كريتور_أنواع_تيمبلات_بيانات": "ansible_creator.types.TemplateData",
    "انسيبل_كريتور_أنواع_جالاكسي_سيرفير": "ansible_creator.types.GalaxyServer",
    "انسيبل_كريتور_أنواع_جالاكسي_سيرفير_إلى_ستشيما": "ansible_creator.types.GalaxyServer.to_schema",
    "انسيبل_كريتور_أنواع_جالاكسي_سيرفير_اس_قاموس": "ansible_creator.types.GalaxyServer.as_dict",
    "انسيبل_كريتور_أنواع_جالاكسي_سيرفير_فروم_قاموس": "ansible_creator.types.GalaxyServer.from_dict",
    "انسيبل_كريتور_أنواع_سكم_سيرفير": "ansible_creator.types.ScmServer",
    "انسيبل_كريتور_أنواع_سكم_سيرفير_إلى_ستشيما": "ansible_creator.types.ScmServer.to_schema",
    "انسيبل_كريتور_أنواع_سكم_سيرفير_اس_قاموس": "ansible_creator.types.ScmServer.as_dict",
    "انسيبل_كريتور_أنواع_سكم_سيرفير_فروم_قاموس": "ansible_creator.types.ScmServer.from_dict",
    "انسيبل_كريتور_أنواع_فاليدات_ساورك_ورل": "ansible_creator.types.validate_source_url",
    "انسيبل_كريتور_أنواع_فاليدات_كوليكتيون_اسم": "ansible_creator.types.validate_collection_name",
    "انسيبل_كريتور_أنواع_فاليدات_كوليكتيون_نوع": "ansible_creator.types.validate_collection_type",
    "انسيبل_كريتور_أنواع_وفيسيال_EE_يماج": "ansible_creator.types.OfficialEEImage",
    "انسيبل_كريتور_إعداد_إعداد": "ansible_creator.config.Config",
    "انسيبل_كريتور_ابي_V1": "ansible_creator.api.V1",
    "انسيبل_كريتور_ابي_V1_بويلد_كوماند": "ansible_creator.api.V1.build_command",
    "انسيبل_كريتور_ابي_V1_ستشيما": "ansible_creator.api.V1.schema",
    "انسيبل_كريتور_ابي_V1_ستشيما_فور": "ansible_creator.api.V1.schema_for",
    "انسيبل_كريتور_ابي_V1_شغّل": "ansible_creator.api.V1.run",
    "انسيبل_كريتور_ابي_كريتور_نتيجة": "ansible_creator.api.CreatorResult",
    "انسيبل_كريتور_ارج_بارسير_بارسير": "ansible_creator.arg_parser.Parser",
    "انسيبل_كريتور_ارج_بارسير_بارسير_بارس_ارجس": "ansible_creator.arg_parser.Parser.parse_args",
    "انسيبل_كريتور_ارج_بارسير_بارسير_بويلد_بارسير": "ansible_creator.arg_parser.Parser.build_parser",
    "انسيبل_كريتور_ارج_بارسير_بارسير_هاندل_ديبريكاتيونس": "ansible_creator.arg_parser.Parser.handle_deprecations",
    "انسيبل_كريتور_اوتبوت_اوتبوت": "ansible_creator.output.Output",
    "انسيبل_كريتور_اوتبوت_اوتبوت_خطأ": "ansible_creator.output.Output.error",
    "انسيبل_كريتور_اوتبوت_اوتبوت_ديبوج": "ansible_creator.output.Output.debug",
    "انسيبل_كريتور_اوتبوت_اوتبوت_سجل": "ansible_creator.output.Output.log",
    "انسيبل_كريتور_اوتبوت_اوتبوت_كريتيكال": "ansible_creator.output.Output.critical",
    "انسيبل_كريتور_اوتبوت_اوتبوت_معلومات": "ansible_creator.output.Output.info",
    "انسيبل_كريتور_اوتبوت_اوتبوت_نوت": "ansible_creator.output.Output.note",
    "انسيبل_كريتور_اوتبوت_اوتبوت_هينت": "ansible_creator.output.Output.hint",
    "انسيبل_كريتور_اوتبوت_اوتبوت_وارنينج": "ansible_creator.output.Output.warning",
    "انسيبل_كريتور_اوتبوت_راوند_هالف_وب": "ansible_creator.output.round_half_up",
    "انسيبل_كريتور_اوتبوت_كولور": "ansible_creator.output.Color",
    "انسيبل_كريتور_اوتبوت_كونسول_ويدث": "ansible_creator.output.console_width",
    "انسيبل_كريتور_اوتبوت_ليفيل": "ansible_creator.output.Level",
    "انسيبل_كريتور_اوتبوت_ليفيل_الأطول_فورماتيد": "ansible_creator.output.Level.longest_formatted",
    "انسيبل_كريتور_اوتبوت_مسج": "ansible_creator.output.Msg",
    "انسيبل_كريتور_اوتبوت_مسج_إلى_أسطر": "ansible_creator.output.Msg.to_lines",
    "انسيبل_كريتور_تيمبلار_تيمبلار": "ansible_creator.templar.Templar",
    "انسيبل_كريتور_تيمبلار_تيمبلار_ريندير_فروم_كونتينت": "ansible_creator.templar.Templar.render_from_content",
    "انسيبل_كريتور_ستشيما_اس_قاموس": "ansible_creator.schema.as_dict",
    "انسيبل_كريتور_ستشيما_فور_كوماند": "ansible_creator.schema.for_command",
    "انسيبل_كريتور_سوبكوماندس_أضف_أضف": "ansible_creator.subcommands.add.Add",
    "انسيبل_كريتور_سوبكوماندس_أضف_أضف_حدّث_جالاكسي_ديبيندينسي": "ansible_creator.subcommands.add.Add.update_galaxy_dependency",
    "انسيبل_كريتور_سوبكوماندس_أضف_أضف_رول_جالاكسي": "ansible_creator.subcommands.add.Add.role_galaxy",
    "انسيبل_كريتور_سوبكوماندس_أضف_أضف_شغّل": "ansible_creator.subcommands.add.Add.run",
    "انسيبل_كريتور_سوبكوماندس_أضف_أضف_فريد_اسم_ين_ديفيل": "ansible_creator.subcommands.add.Add.unique_name_in_devfile",
    "انسيبل_كريتور_سوبكوماندس_ستشيما_ستشيما": "ansible_creator.subcommands.schema.Schema",
    "انسيبل_كريتور_سوبكوماندس_ستشيما_ستشيما_شغّل": "ansible_creator.subcommands.schema.Schema.run",
    "انسيبل_كريتور_سوبكوماندس_ينيت_ينيت": "ansible_creator.subcommands.init.Init",
    "انسيبل_كريتور_سوبكوماندس_ينيت_ينيت_شغّل": "ansible_creator.subcommands.init.Init.run",
    "انسيبل_كريتور_سوبكوماندس_ينيت_ينيت_فريد_اسم_ين_ديفيل": "ansible_creator.subcommands.init.Init.unique_name_in_devfile",
    "انسيبل_كريتور_سوبكوماندس_ينيت_ينيت_ينيت_يكسيستس": "ansible_creator.subcommands.init.Init.init_exists",
    "انسيبل_كريتور_كلي_كلي": "ansible_creator.cli.Cli",
    "انسيبل_كريتور_كلي_كلي_بارس_ارجس": "ansible_creator.cli.Cli.parse_args",
    "انسيبل_كريتور_كلي_كلي_بروسيس_بيندينج_لوجس": "ansible_creator.cli.Cli.process_pending_logs",
    "انسيبل_كريتور_كلي_كلي_شغّل": "ansible_creator.cli.Cli.run",
    "انسيبل_كريتور_كلي_كلي_ينيت_اوتبوت": "ansible_creator.cli.Cli.init_output",
    "انسيبل_كريتور_كلي_مين": "ansible_creator.cli.main",
    "انسيبل_كريتور_وتيلس_اسك_يس_نو": "ansible_creator.utils.ask_yes_no",
    "انسيبل_كريتور_وتيلس_تيرم_فيتوريس": "ansible_creator.utils.TermFeatures",
    "انسيبل_كريتور_وتيلس_تيرم_فيتوريس_أي_ينابليد": "ansible_creator.utils.TermFeatures.any_enabled",
    "انسيبل_كريتور_وتيلس_ديستيناتيون_ملف": "ansible_creator.utils.DestinationFile",
    "انسيبل_كريتور_وتيلس_ديستيناتيون_ملف_احذف_يكسيستينج": "ansible_creator.utils.DestinationFile.remove_existing",
    "انسيبل_كريتور_وتيلس_ديستيناتيون_ملف_ضبط_كونتينت": "ansible_creator.utils.DestinationFile.set_content",
    "انسيبل_كريتور_وتيلس_ديستيناتيون_ملف_كونفليكت": "ansible_creator.utils.DestinationFile.conflict",
    "انسيبل_كريتور_وتيلس_ديستيناتيون_ملف_نيدس_اكتب": "ansible_creator.utils.DestinationFile.needs_write",
    "انسيبل_كريتور_وتيلس_صفّي_ي_سي_باثس_فور_سكم": "ansible_creator.utils.filter_ee_ci_paths_for_scm",
    "انسيبل_كريتور_وتيلس_كوبير": "ansible_creator.utils.Copier",
    "انسيبل_كريتور_وتيلس_كوبير_انسخ_كونتينيرس": "ansible_creator.utils.Copier.copy_containers",
    "انسيبل_كريتور_وتيلس_ملف_قائمة": "ansible_creator.utils.FileList",
    "انسيبل_كريتور_وتيلس_ملف_قائمة_يملك_كونفليكتس": "ansible_creator.utils.FileList.has_conflicts",
    "انسيبل_كريتور_وتيلس_هل_جيتلاب_سي_مسار": "ansible_creator.utils.is_gitlab_ci_path",
    "انسيبل_كريتور_وتيلس_هل_جيثوب_سي_مسار": "ansible_creator.utils.is_github_ci_path",
    "انسيبل_كريتور_وتيلس_والكير": "ansible_creator.utils.Walker",
    "انسيبل_كريتور_وتيلس_والكير_كوليكت_باثس": "ansible_creator.utils.Walker.collect_paths",
    "انسيبل_كريتور_وتيلس_والكير_يتش_وبج": "ansible_creator.utils.Walker.each_obj",
    "انسيبل_كريتور_وتيلس_يكسباند_مسار": "ansible_creator.utils.expand_path",
    "انسيبل_كريتور_يكسيبتيونس_كريتور_خطأ": "ansible_creator.exceptions.CreatorError",
}

ANSIBLE_CREATOR_CONSTS = {
    "انسيبل_كريتور_أنواع_DE_BASE_IMAGE": "ansible_creator.types.DE_BASE_IMAGE",
    "انسيبل_كريتور_أنواع_TYPE_تشيكينج": "ansible_creator.types.TYPE_CHECKING",
    "انسيبل_كريتور_أنواع_افتراضي_BASE_IMAGE": "ansible_creator.types.DEFAULT_BASE_IMAGE",
    "انسيبل_كريتور_أنواع_افتراضي_EE_FILE_NAME": "ansible_creator.types.DEFAULT_EE_FILE_NAME",
    "انسيبل_كريتور_أنواع_افتراضي_بيثون_PATH": "ansible_creator.types.DEFAULT_PYTHON_PATH",
    "انسيبل_كريتور_أنواع_افتراضي_ريجيستري": "ansible_creator.types.DEFAULT_REGISTRY",
    "انسيبل_كريتور_إعداد_TYPE_تشيكينج": "ansible_creator.config.TYPE_CHECKING",
    "انسيبل_كريتور_ارج_بارسير_HAS_ارجكومبليت": "ansible_creator.arg_parser.HAS_ARGCOMPLETE",
    "انسيبل_كريتور_ارج_بارسير_MAX_كوليكتيون_NAME_LEN": "ansible_creator.arg_parser.MAX_COLLECTION_NAME_LEN",
    "انسيبل_كريتور_ارج_بارسير_MIN_كوليكتيون_NAME_LEN": "ansible_creator.arg_parser.MIN_COLLECTION_NAME_LEN",
    "انسيبل_كريتور_ارج_بارسير_TYPE_تشيكينج": "ansible_creator.arg_parser.TYPE_CHECKING",
    "انسيبل_كريتور_اوتبوت_TYPE_تشيكينج": "ansible_creator.output.TYPE_CHECKING",
    "انسيبل_كريتور_اوتبوت_جولدين_RATIO": "ansible_creator.output.GOLDEN_RATIO",
    "انسيبل_كريتور_اوتبوت_كولور_BLACK": "ansible_creator.output.Color.BLACK",
    "انسيبل_كريتور_اوتبوت_كولور_BLUE": "ansible_creator.output.Color.BLUE",
    "انسيبل_كريتور_اوتبوت_كولور_CYAN": "ansible_creator.output.Color.CYAN",
    "انسيبل_كريتور_اوتبوت_كولور_END": "ansible_creator.output.Color.END",
    "انسيبل_كريتور_اوتبوت_كولور_GREEN": "ansible_creator.output.Color.GREEN",
    "انسيبل_كريتور_اوتبوت_كولور_GREY": "ansible_creator.output.Color.GREY",
    "انسيبل_كريتور_اوتبوت_كولور_RED": "ansible_creator.output.Color.RED",
    "انسيبل_كريتور_اوتبوت_كولور_WHITE": "ansible_creator.output.Color.WHITE",
    "انسيبل_كريتور_اوتبوت_كولور_بريغت_BLUE": "ansible_creator.output.Color.BRIGHT_BLUE",
    "انسيبل_كريتور_اوتبوت_كولور_بريغت_CYAN": "ansible_creator.output.Color.BRIGHT_CYAN",
    "انسيبل_كريتور_اوتبوت_كولور_بريغت_GREEN": "ansible_creator.output.Color.BRIGHT_GREEN",
    "انسيبل_كريتور_اوتبوت_كولور_بريغت_RED": "ansible_creator.output.Color.BRIGHT_RED",
    "انسيبل_كريتور_اوتبوت_كولور_بريغت_WHITE": "ansible_creator.output.Color.BRIGHT_WHITE",
    "انسيبل_كريتور_اوتبوت_كولور_بريغت_ماجينتا": "ansible_creator.output.Color.BRIGHT_MAGENTA",
    "انسيبل_كريتور_اوتبوت_كولور_بريغت_يلو": "ansible_creator.output.Color.BRIGHT_YELLOW",
    "انسيبل_كريتور_اوتبوت_كولور_ماجينتا": "ansible_creator.output.Color.MAGENTA",
    "انسيبل_كريتور_اوتبوت_كولور_يلو": "ansible_creator.output.Color.YELLOW",
    "انسيبل_كريتور_بوندليس_ريساورك_باكاج": "ansible_creator.bundles.RESOURCE_PACKAGE",
    "انسيبل_كريتور_تيمبلار_HAS_جينجا2": "ansible_creator.templar.HAS_JINJA2",
    "انسيبل_كريتور_تيمبلار_TYPE_تشيكينج": "ansible_creator.templar.TYPE_CHECKING",
    "انسيبل_كريتور_سوبكوماندس_أضف_TYPE_تشيكينج": "ansible_creator.subcommands.add.TYPE_CHECKING",
    "انسيبل_كريتور_سوبكوماندس_أضف_انسيبل_UTILS": "ansible_creator.subcommands.add.ANSIBLE_UTILS",
    "انسيبل_كريتور_سوبكوماندس_أضف_جالاكسي_YML": "ansible_creator.subcommands.add.GALAXY_YML",
    "انسيبل_كريتور_سوبكوماندس_ستشيما_TYPE_تشيكينج": "ansible_creator.subcommands.schema.TYPE_CHECKING",
    "انسيبل_كريتور_سوبكوماندس_ينيت_TYPE_تشيكينج": "ansible_creator.subcommands.init.TYPE_CHECKING",
    "انسيبل_كريتور_كونستانتس_MIN_كوليكتيون_NAME_LEN": "ansible_creator.constants.MIN_COLLECTION_NAME_LEN",
    "انسيبل_كريتور_وتيلس_TYPE_تشيكينج": "ansible_creator.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['ansible_creator', 'ansible_creator.api', 'ansible_creator.arg_parser', 'ansible_creator.bundles', 'ansible_creator.cli', 'ansible_creator.config', 'ansible_creator.constants', 'ansible_creator.exceptions', 'ansible_creator.output', 'ansible_creator.schema', 'ansible_creator.subcommands.add', 'ansible_creator.subcommands.init', 'ansible_creator.subcommands.schema', 'ansible_creator.templar', 'ansible_creator.types', 'ansible_creator.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ansible_creator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANSIBLE_CREATOR_HELP = [
    "# ansible_creator - مكتبة ansible_creator للغة APL",
]

_ANSIBLE_CREATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ansible_creator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANSIBLE_CREATOR_CONSTS:
        return ANSIBLE_CREATOR_CONSTS[word]
    if word in ANSIBLE_CREATOR_FUNCS:
        return ANSIBLE_CREATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANSIBLE_CREATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANSIBLE_CREATOR_TOKEN.sub(_ansible_creator_replace, text)
