Last updated: 2026-12-04

# مكتبة python_frontmatter للغة APL

مكتبة frontmatter للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `frontmatter`.

## التثبيت

```
عمار مكتبة تحميل python_frontmatter
```

أو من داخل مشروعك:

```apl
استورد frontmatter
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `frontmatter`، فلازم تكون متسطبة:

```
pip install python-frontmatter
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 33، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فرونتماتير_افتراضي_هاندليرس_JSON_هاندلير` | `frontmatter.default_handlers.JSONHandler` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_JSON_هاندلير_حمّل` | `frontmatter.default_handlers.JSONHandler.load` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_JSON_هاندلير_قسّم` | `frontmatter.default_handlers.JSONHandler.split` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_JSON_هاندلير_يكسبورت` | `frontmatter.default_handlers.JSONHandler.export` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_TOML_هاندلير` | `frontmatter.default_handlers.TOMLHandler` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_TOML_هاندلير_حمّل` | `frontmatter.default_handlers.TOMLHandler.load` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_TOML_هاندلير_يكسبورت` | `frontmatter.default_handlers.TOMLHandler.export` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_YAML_هاندلير` | `frontmatter.default_handlers.YAMLHandler` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_YAML_هاندلير_حمّل` | `frontmatter.default_handlers.YAMLHandler.load` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_YAML_هاندلير_يكسبورت` | `frontmatter.default_handlers.YAMLHandler.export` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_أساس_هاندلير` | `frontmatter.default_handlers.BaseHandler` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_أساس_هاندلير_حمّل` | `frontmatter.default_handlers.BaseHandler.load` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_أساس_هاندلير_ديتيكت` | `frontmatter.default_handlers.BaseHandler.detect` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_أساس_هاندلير_فورمات` | `frontmatter.default_handlers.BaseHandler.format` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_أساس_هاندلير_قسّم` | `frontmatter.default_handlers.BaseHandler.split` | دالة |
| `فرونتماتير_افتراضي_هاندليرس_أساس_هاندلير_يكسبورت` | `frontmatter.default_handlers.BaseHandler.export` | دالة |
| `فرونتماتير_بارس` | `frontmatter.parse` | دالة |
| `فرونتماتير_بوست` | `frontmatter.Post` | دالة |
| `فرونتماتير_بوست_إلى_قاموس` | `frontmatter.Post.to_dict` | دالة |
| `فرونتماتير_بوست_جلب` | `frontmatter.Post.get` | دالة |
| `فرونتماتير_بوست_قيم` | `frontmatter.Post.values` | دالة |
| `فرونتماتير_بوست_مفاتيح` | `frontmatter.Post.keys` | دالة |
| `فرونتماتير_تشيك` | `frontmatter.check` | دالة |
| `فرونتماتير_تشيكس` | `frontmatter.checks` | دالة |
| `فرونتماتير_حمّل` | `frontmatter.load` | دالة |
| `فرونتماتير_دومبس` | `frontmatter.dumps` | دالة |
| `فرونتماتير_ديتيكت_فورمات` | `frontmatter.detect_format` | دالة |
| `فرونتماتير_فرّغ` | `frontmatter.dump` | دالة |
| `فرونتماتير_لودس` | `frontmatter.loads` | دالة |
| `فرونتماتير_وتيل_كان_افتح` | `frontmatter.util.can_open` | دالة |
| `فرونتماتير_وتيل_هل_ريدابل` | `frontmatter.util.is_readable` | دالة |
| `فرونتماتير_وتيل_هل_وريتابل` | `frontmatter.util.is_writable` | دالة |
| `فرونتماتير_وتيل_و` | `frontmatter.util.u` | دالة |
| `فرونتماتير_TYPE_تشيكينج` | `frontmatter.TYPE_CHECKING` | ثابت |
| `فرونتماتير_افتراضي_هاندليرس_JSON_هاندلير_END_ديليميتير` | `frontmatter.default_handlers.JSONHandler.END_DELIMITER` | ثابت |
| `فرونتماتير_افتراضي_هاندليرس_JSON_هاندلير_START_ديليميتير` | `frontmatter.default_handlers.JSONHandler.START_DELIMITER` | ثابت |
| `فرونتماتير_افتراضي_هاندليرس_TOML_هاندلير_END_ديليميتير` | `frontmatter.default_handlers.TOMLHandler.END_DELIMITER` | ثابت |
| `فرونتماتير_افتراضي_هاندليرس_TOML_هاندلير_START_ديليميتير` | `frontmatter.default_handlers.TOMLHandler.START_DELIMITER` | ثابت |
| `فرونتماتير_افتراضي_هاندليرس_TYPE_تشيكينج` | `frontmatter.default_handlers.TYPE_CHECKING` | ثابت |
| `فرونتماتير_افتراضي_هاندليرس_YAML_هاندلير_END_ديليميتير` | `frontmatter.default_handlers.YAMLHandler.END_DELIMITER` | ثابت |
| `فرونتماتير_افتراضي_هاندليرس_YAML_هاندلير_START_ديليميتير` | `frontmatter.default_handlers.YAMLHandler.START_DELIMITER` | ثابت |
| `فرونتماتير_افتراضي_هاندليرس_افتراضي_POST_تيمبلات` | `frontmatter.default_handlers.DEFAULT_POST_TEMPLATE` | ثابت |
