"""مولّد تلقائياً — مكتبة picologging لـ APL.

مكتبة picologging للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية picologging، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PICOLOGGING_FUNCS = {
    "بيكو_لوجينج_إعداد_فاليد_يدينت": "picologging.config.valid_ident",
    "بيكو_لوجينج_إعداد_قاموس_إعداد": "picologging.config.dictConfig",
    "بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور": "picologging.config.DictConfigurator",
    "بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_أضف_فيلتيرس": "picologging.config.DictConfigurator.add_filters",
    "بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_أضف_هاندليرس": "picologging.config.DictConfigurator.add_handlers",
    "بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كومون_لوجير_إعداد": "picologging.config.DictConfigurator.common_logger_config",
    "بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كونفيجور": "picologging.config.DictConfigurator.configure",
    "بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كونفيجور_روت": "picologging.config.DictConfigurator.configure_root",
    "بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كونفيجور_صفّي": "picologging.config.DictConfigurator.configure_filter",
    "بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كونفيجور_فورماتير": "picologging.config.DictConfigurator.configure_formatter",
    "بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كونفيجور_لوجير": "picologging.config.DictConfigurator.configure_logger",
    "بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كونفيجور_هاندلير": "picologging.config.DictConfigurator.configure_handler",
    "بيكو_لوجينج_استثناء": "picologging.exception",
    "بيكو_لوجينج_باسيك_إعداد": "picologging.basicConfig",
    "بيكو_لوجينج_بيرسينت_ستيل": "picologging.PercentStyle",
    "بيكو_لوجينج_تدفق_هاندلير": "picologging.StreamHandler",
    "بيكو_لوجينج_تدفق_هاندلير_ضبط_تدفق": "picologging.StreamHandler.setStream",
    "بيكو_لوجينج_تدفق_هاندلير_فلوش": "picologging.StreamHandler.flush",
    "بيكو_لوجينج_تدفق_هاندلير_يميت": "picologging.StreamHandler.emit",
    "بيكو_لوجينج_جلب_لوجير": "picologging.getLogger",
    "بيكو_لوجينج_خطأ": "picologging.error",
    "بيكو_لوجينج_ديبوج": "picologging.debug",
    "بيكو_لوجينج_ديسابل": "picologging.disable",
    "بيكو_لوجينج_سجل": "picologging.log",
    "بيكو_لوجينج_سجل_ريكورد": "picologging.LogRecord",
    "بيكو_لوجينج_سجل_ريكورد_جلب_ميساج": "picologging.LogRecord.getMessage",
    "بيكو_لوجينج_فاتال": "picologging.fatal",
    "بيكو_لوجينج_فورمات_ستيل": "picologging.FormatStyle",
    "بيكو_لوجينج_فورمات_ستيل_فاليدات": "picologging.FormatStyle.validate",
    "بيكو_لوجينج_فورمات_ستيل_فورمات": "picologging.FormatStyle.format",
    "بيكو_لوجينج_فورمات_ستيل_وسيس_وقت": "picologging.FormatStyle.usesTime",
    "بيكو_لوجينج_فورماتير": "picologging.Formatter",
    "بيكو_لوجينج_فورماتير_فورمات": "picologging.Formatter.format",
    "بيكو_لوجينج_فورماتير_فورمات_استثناء": "picologging.Formatter.formatException",
    "بيكو_لوجينج_فورماتير_فورمات_ستاك": "picologging.Formatter.formatStack",
    "بيكو_لوجينج_فورماتير_فورمات_ميساج": "picologging.Formatter.formatMessage",
    "بيكو_لوجينج_فورماتير_وسيس_وقت": "picologging.Formatter.usesTime",
    "بيكو_لوجينج_فيلتيرير": "picologging.Filterer",
    "بيكو_لوجينج_فيلتيرير_أضف_صفّي": "picologging.Filterer.addFilter",
    "بيكو_لوجينج_فيلتيرير_احذف_صفّي": "picologging.Filterer.removeFilter",
    "بيكو_لوجينج_فيلتيرير_صفّي": "picologging.Filterer.filter",
    "بيكو_لوجينج_كريتيكال": "picologging.critical",
    "بيكو_لوجينج_لوجير": "picologging.Logger",
    "بيكو_لوجينج_لوجير_أضف_هاندلير": "picologging.Logger.addHandler",
    "بيكو_لوجينج_لوجير_احذف_هاندلير": "picologging.Logger.removeHandler",
    "بيكو_لوجينج_لوجير_استثناء": "picologging.Logger.exception",
    "بيكو_لوجينج_لوجير_جلب_يفيكتيف_ليفيل": "picologging.Logger.getEffectiveLevel",
    "بيكو_لوجينج_لوجير_خطأ": "picologging.Logger.error",
    "بيكو_لوجينج_لوجير_ديبوج": "picologging.Logger.debug",
    "بيكو_لوجينج_لوجير_سجل": "picologging.Logger.log",
    "بيكو_لوجينج_لوجير_ضبط_ليفيل": "picologging.Logger.setLevel",
    "بيكو_لوجينج_لوجير_فاتال": "picologging.Logger.fatal",
    "بيكو_لوجينج_لوجير_كريتيكال": "picologging.Logger.critical",
    "بيكو_لوجينج_لوجير_معلومات": "picologging.Logger.info",
    "بيكو_لوجينج_لوجير_هل_ينابليد_فور": "picologging.Logger.isEnabledFor",
    "بيكو_لوجينج_لوجير_وارنينج": "picologging.Logger.warning",
    "بيكو_لوجينج_ماك_سجل_ريكورد": "picologging.makeLogRecord",
    "بيكو_لوجينج_ماناجير": "picologging.Manager",
    "بيكو_لوجينج_ماناجير_جلب_لوجير": "picologging.Manager.getLogger",
    "بيكو_لوجينج_ماناجير_ضبط_سجل_ريكورد_فاكتوري": "picologging.Manager.setLogRecordFactory",
    "بيكو_لوجينج_ماناجير_ضبط_لوجير_كلاس": "picologging.Manager.setLoggerClass",
    "بيكو_لوجينج_معلومات": "picologging.info",
    "بيكو_لوجينج_ملف_هاندلير": "picologging.FileHandler",
    "بيكو_لوجينج_ملف_هاندلير_أغلق": "picologging.FileHandler.close",
    "بيكو_لوجينج_ملف_هاندلير_يميت": "picologging.FileHandler.emit",
    "بيكو_لوجينج_نص_فورمات_ستيل": "picologging.StrFormatStyle",
    "بيكو_لوجينج_نول_هاندلير": "picologging.NullHandler",
    "بيكو_لوجينج_نول_هاندلير_هاندل": "picologging.NullHandler.handle",
    "بيكو_لوجينج_نول_هاندلير_يميت": "picologging.NullHandler.emit",
    "بيكو_لوجينج_هاندلير": "picologging.Handler",
    "بيكو_لوجينج_هاندلير_أغلق": "picologging.Handler.close",
    "بيكو_لوجينج_هاندلير_إنشاء_قفل": "picologging.Handler.createLock",
    "بيكو_لوجينج_هاندلير_اكوير": "picologging.Handler.acquire",
    "بيكو_لوجينج_هاندلير_جلب_اسم": "picologging.Handler.get_name",
    "بيكو_لوجينج_هاندلير_ريليس": "picologging.Handler.release",
    "بيكو_لوجينج_هاندلير_ضبط_اسم": "picologging.Handler.set_name",
    "بيكو_لوجينج_هاندلير_ضبط_فورماتير": "picologging.Handler.setFormatter",
    "بيكو_لوجينج_هاندلير_ضبط_ليفيل": "picologging.Handler.setLevel",
    "بيكو_لوجينج_هاندلير_فلوش": "picologging.Handler.flush",
    "بيكو_لوجينج_هاندلير_فورمات": "picologging.Handler.format",
    "بيكو_لوجينج_هاندلير_هاندل": "picologging.Handler.handle",
    "بيكو_لوجينج_هاندلير_هاندل_خطأ": "picologging.Handler.handleError",
    "بيكو_لوجينج_هاندلير_يميت": "picologging.Handler.emit",
    "بيكو_لوجينج_هاندليرس_أساس_روتاتينج_هاندلير": "picologging.handlers.BaseRotatingHandler",
    "بيكو_لوجينج_هاندليرس_أساس_روتاتينج_هاندلير_دو_رولوفير": "picologging.handlers.BaseRotatingHandler.doRollover",
    "بيكو_لوجينج_هاندليرس_أساس_روتاتينج_هاندلير_دوّر": "picologging.handlers.BaseRotatingHandler.rotate",
    "بيكو_لوجينج_هاندليرس_أساس_روتاتينج_هاندلير_روتاتيون_فيلينام": "picologging.handlers.BaseRotatingHandler.rotation_filename",
    "بيكو_لوجينج_هاندليرس_أساس_روتاتينج_هاندلير_شاولد_رولوفير": "picologging.handlers.BaseRotatingHandler.shouldRollover",
    "بيكو_لوجينج_هاندليرس_أساس_روتاتينج_هاندلير_يميت": "picologging.handlers.BaseRotatingHandler.emit",
    "بيكو_لوجينج_هاندليرس_بوفيرينج_هاندلير": "picologging.handlers.BufferingHandler",
    "بيكو_لوجينج_هاندليرس_بوفيرينج_هاندلير_أغلق": "picologging.handlers.BufferingHandler.close",
    "بيكو_لوجينج_هاندليرس_بوفيرينج_هاندلير_فلوش": "picologging.handlers.BufferingHandler.flush",
    "بيكو_لوجينج_هاندليرس_بوفيرينج_هاندلير_يميت": "picologging.handlers.BufferingHandler.emit",
    "بيكو_لوجينج_هاندليرس_تيميد_روتاتينج_ملف_هاندلير": "picologging.handlers.TimedRotatingFileHandler",
    "بيكو_لوجينج_هاندليرس_تيميد_روتاتينج_ملف_هاندلير_جلب_فيليس_إلى_احذف": "picologging.handlers.TimedRotatingFileHandler.getFilesToDelete",
    "بيكو_لوجينج_هاندليرس_تيميد_روتاتينج_ملف_هاندلير_دو_رولوفير": "picologging.handlers.TimedRotatingFileHandler.doRollover",
    "بيكو_لوجينج_هاندليرس_تيميد_روتاتينج_ملف_هاندلير_شاولد_رولوفير": "picologging.handlers.TimedRotatingFileHandler.shouldRollover",
    "بيكو_لوجينج_هاندليرس_تيميد_روتاتينج_ملف_هاندلير_كومبوت_رولوفير": "picologging.handlers.TimedRotatingFileHandler.computeRollover",
    "بيكو_لوجينج_هاندليرس_داتاجرام_هاندلير": "picologging.handlers.DatagramHandler",
    "بيكو_لوجينج_هاندليرس_داتاجرام_هاندلير_سيند": "picologging.handlers.DatagramHandler.send",
    "بيكو_لوجينج_هاندليرس_داتاجرام_هاندلير_ماك_سوكيت": "picologging.handlers.DatagramHandler.makeSocket",
    "بيكو_لوجينج_هاندليرس_روتاتينج_ملف_هاندلير": "picologging.handlers.RotatingFileHandler",
    "بيكو_لوجينج_هاندليرس_روتاتينج_ملف_هاندلير_دو_رولوفير": "picologging.handlers.RotatingFileHandler.doRollover",
    "بيكو_لوجينج_هاندليرس_روتاتينج_ملف_هاندلير_شاولد_رولوفير": "picologging.handlers.RotatingFileHandler.shouldRollover",
    "بيكو_لوجينج_هاندليرس_سوكيت_هاندلير": "picologging.handlers.SocketHandler",
    "بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_أغلق": "picologging.handlers.SocketHandler.close",
    "بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_إنشاء_سوكيت": "picologging.handlers.SocketHandler.createSocket",
    "بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_سيند": "picologging.handlers.SocketHandler.send",
    "بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_ماك_بيكل": "picologging.handlers.SocketHandler.makePickle",
    "بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_ماك_سوكيت": "picologging.handlers.SocketHandler.makeSocket",
    "بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_هاندل_خطأ": "picologging.handlers.SocketHandler.handleError",
    "بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_يميت": "picologging.handlers.SocketHandler.emit",
    "بيكو_لوجينج_هاندليرس_كويوي_ليستينير": "picologging.handlers.QueueListener",
    "بيكو_لوجينج_هاندليرس_كويوي_ليستينير_إيقاف": "picologging.handlers.QueueListener.stop",
    "بيكو_لوجينج_هاندليرس_كويوي_ليستينير_بدء": "picologging.handlers.QueueListener.start",
    "بيكو_لوجينج_هاندليرس_كويوي_ليستينير_بريبار": "picologging.handlers.QueueListener.prepare",
    "بيكو_لوجينج_هاندليرس_كويوي_ليستينير_ديكويوي": "picologging.handlers.QueueListener.dequeue",
    "بيكو_لوجينج_هاندليرس_كويوي_ليستينير_هاندل": "picologging.handlers.QueueListener.handle",
    "بيكو_لوجينج_هاندليرس_كويوي_ليستينير_ينكويوي_سينتينيل": "picologging.handlers.QueueListener.enqueue_sentinel",
    "بيكو_لوجينج_هاندليرس_كويوي_هاندلير": "picologging.handlers.QueueHandler",
    "بيكو_لوجينج_هاندليرس_كويوي_هاندلير_بريبار": "picologging.handlers.QueueHandler.prepare",
    "بيكو_لوجينج_هاندليرس_كويوي_هاندلير_يميت": "picologging.handlers.QueueHandler.emit",
    "بيكو_لوجينج_هاندليرس_كويوي_هاندلير_ينكويوي": "picologging.handlers.QueueHandler.enqueue",
    "بيكو_لوجينج_هاندليرس_ميموري_هاندلير": "picologging.handlers.MemoryHandler",
    "بيكو_لوجينج_هاندليرس_ميموري_هاندلير_أغلق": "picologging.handlers.MemoryHandler.close",
    "بيكو_لوجينج_هاندليرس_ميموري_هاندلير_ضبط_تارجيت": "picologging.handlers.MemoryHandler.setTarget",
    "بيكو_لوجينج_هاندليرس_ميموري_هاندلير_فلوش": "picologging.handlers.MemoryHandler.flush",
    "بيكو_لوجينج_هاندليرس_ميموري_هاندلير_يميت": "picologging.handlers.MemoryHandler.emit",
    "بيكو_لوجينج_هاندليرس_واتشيد_ملف_هاندلير": "picologging.handlers.WatchedFileHandler",
    "بيكو_لوجينج_هاندليرس_واتشيد_ملف_هاندلير_ريوبين_يف_نيديد": "picologging.handlers.WatchedFileHandler.reopenIfNeeded",
    "بيكو_لوجينج_هاندليرس_واتشيد_ملف_هاندلير_يميت": "picologging.handlers.WatchedFileHandler.emit",
    "بيكو_لوجينج_وارن": "picologging.warn",
    "بيكو_لوجينج_وارنينج": "picologging.warning",
}

PICOLOGGING_CONSTS = {
    "بيكو_لوجينج_BASIC_فورمات": "picologging.BASIC_FORMAT",
    "بيكو_لوجينج_DEBUG": "picologging.DEBUG",
    "بيكو_لوجينج_ERROR": "picologging.ERROR",
    "بيكو_لوجينج_FATAL": "picologging.FATAL",
    "بيكو_لوجينج_INFO": "picologging.INFO",
    "بيكو_لوجينج_WARN": "picologging.WARN",
    "بيكو_لوجينج_كريتيكال_2": "picologging.CRITICAL",
    "بيكو_لوجينج_نوتسيت": "picologging.NOTSET",
    "بيكو_لوجينج_وارنينج_2": "picologging.WARNING",
}

IMPORT_MODULES = ['picologging', 'picologging.config', 'picologging.handlers']
IMPORT_CHECK = r"(?<![\w.])(?:picologging)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PICOLOGGING_HELP = [
    "# picologging - مكتبة picologging للغة APL",
]

_PICOLOGGING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _picologging_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PICOLOGGING_CONSTS:
        return PICOLOGGING_CONSTS[word]
    if word in PICOLOGGING_FUNCS:
        return PICOLOGGING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PICOLOGGING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PICOLOGGING_TOKEN.sub(_picologging_replace, text)
