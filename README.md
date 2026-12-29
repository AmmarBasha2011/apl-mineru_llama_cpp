Last updated: 2026-12-06

# مكتبة mineru_llama_cpp للغة APL

مكتبة mineru_llama_cpp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mineru_llama_cpp`.

## التثبيت

```
عمار مكتبة تحميل mineru_llama_cpp
```

أو من داخل مشروعك:

```apl
استورد mineru_llama_cpp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mineru_llama_cpp`، فلازم تكون متسطبة:

```
pip install mineru-llama-cpp
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 23، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مينيرو_لاما_كب_أنواع_جينيرات_مقطع` | `mineru_llama_cpp.types.GenerateChunk` | دالة |
| `مينيرو_لاما_كب_أنواع_جينيرات_نتيجة` | `mineru_llama_cpp.types.GenerateResult` | دالة |
| `مينيرو_لاما_كب_أنواع_جينيراتيون_تيمينجس` | `mineru_llama_cpp.types.GenerationTimings` | دالة |
| `مينيرو_لاما_كب_أنواع_ميساج` | `mineru_llama_cpp.types.Message` | دالة |
| `مينيرو_لاما_كب_أنواع_نص_جزء` | `mineru_llama_cpp.types.TextPart` | دالة |
| `مينيرو_لاما_كب_أنواع_يماج_URL` | `mineru_llama_cpp.types.ImageURL` | دالة |
| `مينيرو_لاما_كب_أنواع_يماج_جزء` | `mineru_llama_cpp.types.ImagePart` | دالة |
| `مينيرو_لاما_كب_سامبلينج_سامبلينج_بارامس` | `mineru_llama_cpp.sampling.SamplingParams` | دالة |
| `مينيرو_لاما_كب_سامبلينج_سامبلينج_بارامس_إلى_جسون_فيلدس` | `mineru_llama_cpp.sampling.SamplingParams.to_json_fields` | دالة |
| `مينيرو_لاما_كب_يكسيبتيونس_كونتيكست_يكسيديد_خطأ` | `mineru_llama_cpp.exceptions.ContextExceededError` | دالة |
| `مينيرو_لاما_كب_يكسيبتيونس_مينيرو_لاما_كب_خطأ` | `mineru_llama_cpp.exceptions.MineruLlamaCppError` | دالة |
| `مينيرو_لاما_كب_يكسيبتيونس_ينجين_خطأ` | `mineru_llama_cpp.exceptions.EngineError` | دالة |
| `مينيرو_لاما_كب_يكسيبتيونس_ينجين_كلوسيد_خطأ` | `mineru_llama_cpp.exceptions.EngineClosedError` | دالة |
| `مينيرو_لاما_كب_يكسيبتيونس_ينجين_ونافيلابل_خطأ` | `mineru_llama_cpp.exceptions.EngineUnavailableError` | دالة |
| `مينيرو_لاما_كب_يكسيبتيونس_ينفاليد_ريكويست_خطأ` | `mineru_llama_cpp.exceptions.InvalidRequestError` | دالة |
| `مينيرو_لاما_كب_ينجين_ينجين` | `mineru_llama_cpp.engine.Engine` | دالة |
| `مينيرو_لاما_كب_ينجين_ينجين_أغلق` | `mineru_llama_cpp.engine.Engine.close` | دالة |
| `مينيرو_لاما_كب_ينجين_ينجين_اجينيرات` | `mineru_llama_cpp.engine.Engine.agenerate` | دالة |
| `مينيرو_لاما_كب_ينجين_ينجين_استريم` | `mineru_llama_cpp.engine.Engine.astream` | دالة |
| `مينيرو_لاما_كب_ينجين_ينجين_اكلوس` | `mineru_llama_cpp.engine.Engine.aclose` | دالة |
| `مينيرو_لاما_كب_ينجين_ينجين_تدفق` | `mineru_llama_cpp.engine.Engine.stream` | دالة |
| `مينيرو_لاما_كب_ينجين_ينجين_تشيك_هيلث` | `mineru_llama_cpp.engine.Engine.check_health` | دالة |
| `مينيرو_لاما_كب_ينجين_ينجين_جينيرات` | `mineru_llama_cpp.engine.Engine.generate` | دالة |
| `مينيرو_لاما_كب_LOG_LEVEL_DEBUG` | `mineru_llama_cpp.LOG_LEVEL_DEBUG` | ثابت |
| `مينيرو_لاما_كب_LOG_LEVEL_ERROR` | `mineru_llama_cpp.LOG_LEVEL_ERROR` | ثابت |
| `مينيرو_لاما_كب_LOG_LEVEL_INFO` | `mineru_llama_cpp.LOG_LEVEL_INFO` | ثابت |
| `مينيرو_لاما_كب_LOG_LEVEL_TRACE` | `mineru_llama_cpp.LOG_LEVEL_TRACE` | ثابت |
| `مينيرو_لاما_كب_LOG_LEVEL_WARN` | `mineru_llama_cpp.LOG_LEVEL_WARN` | ثابت |
| `مينيرو_لاما_كب_LOG_LEVEL_اوتبوت` | `mineru_llama_cpp.LOG_LEVEL_OUTPUT` | ثابت |
| `مينيرو_لاما_كب_فيربوسيتي_LOG_LEVEL_DEBUG` | `mineru_llama_cpp.verbosity.LOG_LEVEL_DEBUG` | ثابت |
| `مينيرو_لاما_كب_فيربوسيتي_LOG_LEVEL_ERROR` | `mineru_llama_cpp.verbosity.LOG_LEVEL_ERROR` | ثابت |
| `مينيرو_لاما_كب_فيربوسيتي_LOG_LEVEL_INFO` | `mineru_llama_cpp.verbosity.LOG_LEVEL_INFO` | ثابت |
| `مينيرو_لاما_كب_فيربوسيتي_LOG_LEVEL_TRACE` | `mineru_llama_cpp.verbosity.LOG_LEVEL_TRACE` | ثابت |
| `مينيرو_لاما_كب_فيربوسيتي_LOG_LEVEL_WARN` | `mineru_llama_cpp.verbosity.LOG_LEVEL_WARN` | ثابت |
| `مينيرو_لاما_كب_فيربوسيتي_LOG_LEVEL_اوتبوت` | `mineru_llama_cpp.verbosity.LOG_LEVEL_OUTPUT` | ثابت |
| `مينيرو_لاما_كب_ينجين_LOG_LEVEL_WARN` | `mineru_llama_cpp.engine.LOG_LEVEL_WARN` | ثابت |
