Last updated: 2026-12-18

# مكتبة picologging للغة APL

مكتبة picologging للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `picologging`.

## التثبيت

```
عمار مكتبة تحميل picologging
```

أو من داخل مشروعك:

```apl
استورد picologging
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `picologging`، فلازم تكون متسطبة:

```
pip install picologging
```

## الكلمات اللي بتضيفها

**142 عنصراً عربياً** (الدوال: 133، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكو_لوجينج_إعداد_فاليد_يدينت` | `picologging.config.valid_ident` | دالة |
| `بيكو_لوجينج_إعداد_قاموس_إعداد` | `picologging.config.dictConfig` | دالة |
| `بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور` | `picologging.config.DictConfigurator` | دالة |
| `بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_أضف_فيلتيرس` | `picologging.config.DictConfigurator.add_filters` | دالة |
| `بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_أضف_هاندليرس` | `picologging.config.DictConfigurator.add_handlers` | دالة |
| `بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كومون_لوجير_إعداد` | `picologging.config.DictConfigurator.common_logger_config` | دالة |
| `بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كونفيجور` | `picologging.config.DictConfigurator.configure` | دالة |
| `بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كونفيجور_روت` | `picologging.config.DictConfigurator.configure_root` | دالة |
| `بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كونفيجور_صفّي` | `picologging.config.DictConfigurator.configure_filter` | دالة |
| `بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كونفيجور_فورماتير` | `picologging.config.DictConfigurator.configure_formatter` | دالة |
| `بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كونفيجور_لوجير` | `picologging.config.DictConfigurator.configure_logger` | دالة |
| `بيكو_لوجينج_إعداد_قاموس_كونفيجوراتور_كونفيجور_هاندلير` | `picologging.config.DictConfigurator.configure_handler` | دالة |
| `بيكو_لوجينج_استثناء` | `picologging.exception` | دالة |
| `بيكو_لوجينج_باسيك_إعداد` | `picologging.basicConfig` | دالة |
| `بيكو_لوجينج_بيرسينت_ستيل` | `picologging.PercentStyle` | دالة |
| `بيكو_لوجينج_تدفق_هاندلير` | `picologging.StreamHandler` | دالة |
| `بيكو_لوجينج_تدفق_هاندلير_ضبط_تدفق` | `picologging.StreamHandler.setStream` | دالة |
| `بيكو_لوجينج_تدفق_هاندلير_فلوش` | `picologging.StreamHandler.flush` | دالة |
| `بيكو_لوجينج_تدفق_هاندلير_يميت` | `picologging.StreamHandler.emit` | دالة |
| `بيكو_لوجينج_جلب_لوجير` | `picologging.getLogger` | دالة |
| `بيكو_لوجينج_خطأ` | `picologging.error` | دالة |
| `بيكو_لوجينج_ديبوج` | `picologging.debug` | دالة |
| `بيكو_لوجينج_ديسابل` | `picologging.disable` | دالة |
| `بيكو_لوجينج_سجل` | `picologging.log` | دالة |
| `بيكو_لوجينج_سجل_ريكورد` | `picologging.LogRecord` | دالة |
| `بيكو_لوجينج_سجل_ريكورد_جلب_ميساج` | `picologging.LogRecord.getMessage` | دالة |
| `بيكو_لوجينج_فاتال` | `picologging.fatal` | دالة |
| `بيكو_لوجينج_فورمات_ستيل` | `picologging.FormatStyle` | دالة |
| `بيكو_لوجينج_فورمات_ستيل_فاليدات` | `picologging.FormatStyle.validate` | دالة |
| `بيكو_لوجينج_فورمات_ستيل_فورمات` | `picologging.FormatStyle.format` | دالة |
| `بيكو_لوجينج_فورمات_ستيل_وسيس_وقت` | `picologging.FormatStyle.usesTime` | دالة |
| `بيكو_لوجينج_فورماتير` | `picologging.Formatter` | دالة |
| `بيكو_لوجينج_فورماتير_فورمات` | `picologging.Formatter.format` | دالة |
| `بيكو_لوجينج_فورماتير_فورمات_استثناء` | `picologging.Formatter.formatException` | دالة |
| `بيكو_لوجينج_فورماتير_فورمات_ستاك` | `picologging.Formatter.formatStack` | دالة |
| `بيكو_لوجينج_فورماتير_فورمات_ميساج` | `picologging.Formatter.formatMessage` | دالة |
| `بيكو_لوجينج_فورماتير_وسيس_وقت` | `picologging.Formatter.usesTime` | دالة |
| `بيكو_لوجينج_فيلتيرير` | `picologging.Filterer` | دالة |
| `بيكو_لوجينج_فيلتيرير_أضف_صفّي` | `picologging.Filterer.addFilter` | دالة |
| `بيكو_لوجينج_فيلتيرير_احذف_صفّي` | `picologging.Filterer.removeFilter` | دالة |
| `بيكو_لوجينج_فيلتيرير_صفّي` | `picologging.Filterer.filter` | دالة |
| `بيكو_لوجينج_كريتيكال` | `picologging.critical` | دالة |
| `بيكو_لوجينج_لوجير` | `picologging.Logger` | دالة |
| `بيكو_لوجينج_لوجير_أضف_هاندلير` | `picologging.Logger.addHandler` | دالة |
| `بيكو_لوجينج_لوجير_احذف_هاندلير` | `picologging.Logger.removeHandler` | دالة |
| `بيكو_لوجينج_لوجير_استثناء` | `picologging.Logger.exception` | دالة |
| `بيكو_لوجينج_لوجير_جلب_يفيكتيف_ليفيل` | `picologging.Logger.getEffectiveLevel` | دالة |
| `بيكو_لوجينج_لوجير_خطأ` | `picologging.Logger.error` | دالة |
| `بيكو_لوجينج_لوجير_ديبوج` | `picologging.Logger.debug` | دالة |
| `بيكو_لوجينج_لوجير_سجل` | `picologging.Logger.log` | دالة |
| `بيكو_لوجينج_لوجير_ضبط_ليفيل` | `picologging.Logger.setLevel` | دالة |
| `بيكو_لوجينج_لوجير_فاتال` | `picologging.Logger.fatal` | دالة |
| `بيكو_لوجينج_لوجير_كريتيكال` | `picologging.Logger.critical` | دالة |
| `بيكو_لوجينج_لوجير_معلومات` | `picologging.Logger.info` | دالة |
| `بيكو_لوجينج_لوجير_هل_ينابليد_فور` | `picologging.Logger.isEnabledFor` | دالة |
| `بيكو_لوجينج_لوجير_وارنينج` | `picologging.Logger.warning` | دالة |
| `بيكو_لوجينج_ماك_سجل_ريكورد` | `picologging.makeLogRecord` | دالة |
| `بيكو_لوجينج_ماناجير` | `picologging.Manager` | دالة |
| `بيكو_لوجينج_ماناجير_جلب_لوجير` | `picologging.Manager.getLogger` | دالة |
| `بيكو_لوجينج_ماناجير_ضبط_سجل_ريكورد_فاكتوري` | `picologging.Manager.setLogRecordFactory` | دالة |
| `بيكو_لوجينج_ماناجير_ضبط_لوجير_كلاس` | `picologging.Manager.setLoggerClass` | دالة |
| `بيكو_لوجينج_معلومات` | `picologging.info` | دالة |
| `بيكو_لوجينج_ملف_هاندلير` | `picologging.FileHandler` | دالة |
| `بيكو_لوجينج_ملف_هاندلير_أغلق` | `picologging.FileHandler.close` | دالة |
| `بيكو_لوجينج_ملف_هاندلير_يميت` | `picologging.FileHandler.emit` | دالة |
| `بيكو_لوجينج_نص_فورمات_ستيل` | `picologging.StrFormatStyle` | دالة |
| `بيكو_لوجينج_نول_هاندلير` | `picologging.NullHandler` | دالة |
| `بيكو_لوجينج_نول_هاندلير_هاندل` | `picologging.NullHandler.handle` | دالة |
| `بيكو_لوجينج_نول_هاندلير_يميت` | `picologging.NullHandler.emit` | دالة |
| `بيكو_لوجينج_هاندلير` | `picologging.Handler` | دالة |
| `بيكو_لوجينج_هاندلير_أغلق` | `picologging.Handler.close` | دالة |
| `بيكو_لوجينج_هاندلير_إنشاء_قفل` | `picologging.Handler.createLock` | دالة |
| `بيكو_لوجينج_هاندلير_اكوير` | `picologging.Handler.acquire` | دالة |
| `بيكو_لوجينج_هاندلير_جلب_اسم` | `picologging.Handler.get_name` | دالة |
| `بيكو_لوجينج_هاندلير_ريليس` | `picologging.Handler.release` | دالة |
| `بيكو_لوجينج_هاندلير_ضبط_اسم` | `picologging.Handler.set_name` | دالة |
| `بيكو_لوجينج_هاندلير_ضبط_فورماتير` | `picologging.Handler.setFormatter` | دالة |
| `بيكو_لوجينج_هاندلير_ضبط_ليفيل` | `picologging.Handler.setLevel` | دالة |
| `بيكو_لوجينج_هاندلير_فلوش` | `picologging.Handler.flush` | دالة |
| `بيكو_لوجينج_هاندلير_فورمات` | `picologging.Handler.format` | دالة |
| `بيكو_لوجينج_هاندلير_هاندل` | `picologging.Handler.handle` | دالة |
| `بيكو_لوجينج_هاندلير_هاندل_خطأ` | `picologging.Handler.handleError` | دالة |
| `بيكو_لوجينج_هاندلير_يميت` | `picologging.Handler.emit` | دالة |
| `بيكو_لوجينج_هاندليرس_أساس_روتاتينج_هاندلير` | `picologging.handlers.BaseRotatingHandler` | دالة |
| `بيكو_لوجينج_هاندليرس_أساس_روتاتينج_هاندلير_دو_رولوفير` | `picologging.handlers.BaseRotatingHandler.doRollover` | دالة |
| `بيكو_لوجينج_هاندليرس_أساس_روتاتينج_هاندلير_دوّر` | `picologging.handlers.BaseRotatingHandler.rotate` | دالة |
| `بيكو_لوجينج_هاندليرس_أساس_روتاتينج_هاندلير_روتاتيون_فيلينام` | `picologging.handlers.BaseRotatingHandler.rotation_filename` | دالة |
| `بيكو_لوجينج_هاندليرس_أساس_روتاتينج_هاندلير_شاولد_رولوفير` | `picologging.handlers.BaseRotatingHandler.shouldRollover` | دالة |
| `بيكو_لوجينج_هاندليرس_أساس_روتاتينج_هاندلير_يميت` | `picologging.handlers.BaseRotatingHandler.emit` | دالة |
| `بيكو_لوجينج_هاندليرس_بوفيرينج_هاندلير` | `picologging.handlers.BufferingHandler` | دالة |
| `بيكو_لوجينج_هاندليرس_بوفيرينج_هاندلير_أغلق` | `picologging.handlers.BufferingHandler.close` | دالة |
| `بيكو_لوجينج_هاندليرس_بوفيرينج_هاندلير_فلوش` | `picologging.handlers.BufferingHandler.flush` | دالة |
| `بيكو_لوجينج_هاندليرس_بوفيرينج_هاندلير_يميت` | `picologging.handlers.BufferingHandler.emit` | دالة |
| `بيكو_لوجينج_هاندليرس_تيميد_روتاتينج_ملف_هاندلير` | `picologging.handlers.TimedRotatingFileHandler` | دالة |
| `بيكو_لوجينج_هاندليرس_تيميد_روتاتينج_ملف_هاندلير_جلب_فيليس_إلى_احذف` | `picologging.handlers.TimedRotatingFileHandler.getFilesToDelete` | دالة |
| `بيكو_لوجينج_هاندليرس_تيميد_روتاتينج_ملف_هاندلير_دو_رولوفير` | `picologging.handlers.TimedRotatingFileHandler.doRollover` | دالة |
| `بيكو_لوجينج_هاندليرس_تيميد_روتاتينج_ملف_هاندلير_شاولد_رولوفير` | `picologging.handlers.TimedRotatingFileHandler.shouldRollover` | دالة |
| `بيكو_لوجينج_هاندليرس_تيميد_روتاتينج_ملف_هاندلير_كومبوت_رولوفير` | `picologging.handlers.TimedRotatingFileHandler.computeRollover` | دالة |
| `بيكو_لوجينج_هاندليرس_داتاجرام_هاندلير` | `picologging.handlers.DatagramHandler` | دالة |
| `بيكو_لوجينج_هاندليرس_داتاجرام_هاندلير_سيند` | `picologging.handlers.DatagramHandler.send` | دالة |
| `بيكو_لوجينج_هاندليرس_داتاجرام_هاندلير_ماك_سوكيت` | `picologging.handlers.DatagramHandler.makeSocket` | دالة |
| `بيكو_لوجينج_هاندليرس_روتاتينج_ملف_هاندلير` | `picologging.handlers.RotatingFileHandler` | دالة |
| `بيكو_لوجينج_هاندليرس_روتاتينج_ملف_هاندلير_دو_رولوفير` | `picologging.handlers.RotatingFileHandler.doRollover` | دالة |
| `بيكو_لوجينج_هاندليرس_روتاتينج_ملف_هاندلير_شاولد_رولوفير` | `picologging.handlers.RotatingFileHandler.shouldRollover` | دالة |
| `بيكو_لوجينج_هاندليرس_سوكيت_هاندلير` | `picologging.handlers.SocketHandler` | دالة |
| `بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_أغلق` | `picologging.handlers.SocketHandler.close` | دالة |
| `بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_إنشاء_سوكيت` | `picologging.handlers.SocketHandler.createSocket` | دالة |
| `بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_سيند` | `picologging.handlers.SocketHandler.send` | دالة |
| `بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_ماك_بيكل` | `picologging.handlers.SocketHandler.makePickle` | دالة |
| `بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_ماك_سوكيت` | `picologging.handlers.SocketHandler.makeSocket` | دالة |
| `بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_هاندل_خطأ` | `picologging.handlers.SocketHandler.handleError` | دالة |
| `بيكو_لوجينج_هاندليرس_سوكيت_هاندلير_يميت` | `picologging.handlers.SocketHandler.emit` | دالة |
| `بيكو_لوجينج_هاندليرس_كويوي_ليستينير` | `picologging.handlers.QueueListener` | دالة |
| `بيكو_لوجينج_هاندليرس_كويوي_ليستينير_إيقاف` | `picologging.handlers.QueueListener.stop` | دالة |
| `بيكو_لوجينج_هاندليرس_كويوي_ليستينير_بدء` | `picologging.handlers.QueueListener.start` | دالة |
| `بيكو_لوجينج_هاندليرس_كويوي_ليستينير_بريبار` | `picologging.handlers.QueueListener.prepare` | دالة |
| `بيكو_لوجينج_هاندليرس_كويوي_ليستينير_ديكويوي` | `picologging.handlers.QueueListener.dequeue` | دالة |
| `بيكو_لوجينج_هاندليرس_كويوي_ليستينير_هاندل` | `picologging.handlers.QueueListener.handle` | دالة |
| `بيكو_لوجينج_هاندليرس_كويوي_ليستينير_ينكويوي_سينتينيل` | `picologging.handlers.QueueListener.enqueue_sentinel` | دالة |
| `بيكو_لوجينج_هاندليرس_كويوي_هاندلير` | `picologging.handlers.QueueHandler` | دالة |
| `بيكو_لوجينج_هاندليرس_كويوي_هاندلير_بريبار` | `picologging.handlers.QueueHandler.prepare` | دالة |
| `بيكو_لوجينج_هاندليرس_كويوي_هاندلير_يميت` | `picologging.handlers.QueueHandler.emit` | دالة |
| `بيكو_لوجينج_هاندليرس_كويوي_هاندلير_ينكويوي` | `picologging.handlers.QueueHandler.enqueue` | دالة |
| `بيكو_لوجينج_هاندليرس_ميموري_هاندلير` | `picologging.handlers.MemoryHandler` | دالة |
| `بيكو_لوجينج_هاندليرس_ميموري_هاندلير_أغلق` | `picologging.handlers.MemoryHandler.close` | دالة |
| `بيكو_لوجينج_هاندليرس_ميموري_هاندلير_ضبط_تارجيت` | `picologging.handlers.MemoryHandler.setTarget` | دالة |
| `بيكو_لوجينج_هاندليرس_ميموري_هاندلير_فلوش` | `picologging.handlers.MemoryHandler.flush` | دالة |
| `بيكو_لوجينج_هاندليرس_ميموري_هاندلير_يميت` | `picologging.handlers.MemoryHandler.emit` | دالة |
| `بيكو_لوجينج_هاندليرس_واتشيد_ملف_هاندلير` | `picologging.handlers.WatchedFileHandler` | دالة |
| `بيكو_لوجينج_هاندليرس_واتشيد_ملف_هاندلير_ريوبين_يف_نيديد` | `picologging.handlers.WatchedFileHandler.reopenIfNeeded` | دالة |
| `بيكو_لوجينج_هاندليرس_واتشيد_ملف_هاندلير_يميت` | `picologging.handlers.WatchedFileHandler.emit` | دالة |
| `بيكو_لوجينج_وارن` | `picologging.warn` | دالة |
| `بيكو_لوجينج_وارنينج` | `picologging.warning` | دالة |
| `بيكو_لوجينج_BASIC_فورمات` | `picologging.BASIC_FORMAT` | ثابت |
| `بيكو_لوجينج_DEBUG` | `picologging.DEBUG` | ثابت |
| `بيكو_لوجينج_ERROR` | `picologging.ERROR` | ثابت |
| `بيكو_لوجينج_FATAL` | `picologging.FATAL` | ثابت |
| `بيكو_لوجينج_INFO` | `picologging.INFO` | ثابت |
| `بيكو_لوجينج_WARN` | `picologging.WARN` | ثابت |
| `بيكو_لوجينج_كريتيكال_2` | `picologging.CRITICAL` | ثابت |
| `بيكو_لوجينج_نوتسيت` | `picologging.NOTSET` | ثابت |
| `بيكو_لوجينج_وارنينج_2` | `picologging.WARNING` | ثابت |
