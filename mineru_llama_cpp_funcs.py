"""مولّد تلقائياً — مكتبة mineru_llama_cpp لـ APL.

مكتبة mineru_llama_cpp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mineru_llama_cpp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINERU_LLAMA_CPP_FUNCS = {
    "مينيرو_لاما_كب_أنواع_جينيرات_مقطع": "mineru_llama_cpp.types.GenerateChunk",
    "مينيرو_لاما_كب_أنواع_جينيرات_نتيجة": "mineru_llama_cpp.types.GenerateResult",
    "مينيرو_لاما_كب_أنواع_جينيراتيون_تيمينجس": "mineru_llama_cpp.types.GenerationTimings",
    "مينيرو_لاما_كب_أنواع_ميساج": "mineru_llama_cpp.types.Message",
    "مينيرو_لاما_كب_أنواع_نص_جزء": "mineru_llama_cpp.types.TextPart",
    "مينيرو_لاما_كب_أنواع_يماج_URL": "mineru_llama_cpp.types.ImageURL",
    "مينيرو_لاما_كب_أنواع_يماج_جزء": "mineru_llama_cpp.types.ImagePart",
    "مينيرو_لاما_كب_سامبلينج_سامبلينج_بارامس": "mineru_llama_cpp.sampling.SamplingParams",
    "مينيرو_لاما_كب_سامبلينج_سامبلينج_بارامس_إلى_جسون_فيلدس": "mineru_llama_cpp.sampling.SamplingParams.to_json_fields",
    "مينيرو_لاما_كب_يكسيبتيونس_كونتيكست_يكسيديد_خطأ": "mineru_llama_cpp.exceptions.ContextExceededError",
    "مينيرو_لاما_كب_يكسيبتيونس_مينيرو_لاما_كب_خطأ": "mineru_llama_cpp.exceptions.MineruLlamaCppError",
    "مينيرو_لاما_كب_يكسيبتيونس_ينجين_خطأ": "mineru_llama_cpp.exceptions.EngineError",
    "مينيرو_لاما_كب_يكسيبتيونس_ينجين_كلوسيد_خطأ": "mineru_llama_cpp.exceptions.EngineClosedError",
    "مينيرو_لاما_كب_يكسيبتيونس_ينجين_ونافيلابل_خطأ": "mineru_llama_cpp.exceptions.EngineUnavailableError",
    "مينيرو_لاما_كب_يكسيبتيونس_ينفاليد_ريكويست_خطأ": "mineru_llama_cpp.exceptions.InvalidRequestError",
    "مينيرو_لاما_كب_ينجين_ينجين": "mineru_llama_cpp.engine.Engine",
    "مينيرو_لاما_كب_ينجين_ينجين_أغلق": "mineru_llama_cpp.engine.Engine.close",
    "مينيرو_لاما_كب_ينجين_ينجين_اجينيرات": "mineru_llama_cpp.engine.Engine.agenerate",
    "مينيرو_لاما_كب_ينجين_ينجين_استريم": "mineru_llama_cpp.engine.Engine.astream",
    "مينيرو_لاما_كب_ينجين_ينجين_اكلوس": "mineru_llama_cpp.engine.Engine.aclose",
    "مينيرو_لاما_كب_ينجين_ينجين_تدفق": "mineru_llama_cpp.engine.Engine.stream",
    "مينيرو_لاما_كب_ينجين_ينجين_تشيك_هيلث": "mineru_llama_cpp.engine.Engine.check_health",
    "مينيرو_لاما_كب_ينجين_ينجين_جينيرات": "mineru_llama_cpp.engine.Engine.generate",
}

MINERU_LLAMA_CPP_CONSTS = {
    "مينيرو_لاما_كب_LOG_LEVEL_DEBUG": "mineru_llama_cpp.LOG_LEVEL_DEBUG",
    "مينيرو_لاما_كب_LOG_LEVEL_ERROR": "mineru_llama_cpp.LOG_LEVEL_ERROR",
    "مينيرو_لاما_كب_LOG_LEVEL_INFO": "mineru_llama_cpp.LOG_LEVEL_INFO",
    "مينيرو_لاما_كب_LOG_LEVEL_TRACE": "mineru_llama_cpp.LOG_LEVEL_TRACE",
    "مينيرو_لاما_كب_LOG_LEVEL_WARN": "mineru_llama_cpp.LOG_LEVEL_WARN",
    "مينيرو_لاما_كب_LOG_LEVEL_اوتبوت": "mineru_llama_cpp.LOG_LEVEL_OUTPUT",
    "مينيرو_لاما_كب_فيربوسيتي_LOG_LEVEL_DEBUG": "mineru_llama_cpp.verbosity.LOG_LEVEL_DEBUG",
    "مينيرو_لاما_كب_فيربوسيتي_LOG_LEVEL_ERROR": "mineru_llama_cpp.verbosity.LOG_LEVEL_ERROR",
    "مينيرو_لاما_كب_فيربوسيتي_LOG_LEVEL_INFO": "mineru_llama_cpp.verbosity.LOG_LEVEL_INFO",
    "مينيرو_لاما_كب_فيربوسيتي_LOG_LEVEL_TRACE": "mineru_llama_cpp.verbosity.LOG_LEVEL_TRACE",
    "مينيرو_لاما_كب_فيربوسيتي_LOG_LEVEL_WARN": "mineru_llama_cpp.verbosity.LOG_LEVEL_WARN",
    "مينيرو_لاما_كب_فيربوسيتي_LOG_LEVEL_اوتبوت": "mineru_llama_cpp.verbosity.LOG_LEVEL_OUTPUT",
    "مينيرو_لاما_كب_ينجين_LOG_LEVEL_WARN": "mineru_llama_cpp.engine.LOG_LEVEL_WARN",
}

IMPORT_MODULES = ['mineru_llama_cpp', 'mineru_llama_cpp.engine', 'mineru_llama_cpp.exceptions', 'mineru_llama_cpp.sampling', 'mineru_llama_cpp.types', 'mineru_llama_cpp.verbosity']
IMPORT_CHECK = r"(?<![\w.])(?:mineru_llama_cpp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINERU_LLAMA_CPP_HELP = [
    "# mineru_llama_cpp - مكتبة mineru_llama_cpp للغة APL",
]

_MINERU_LLAMA_CPP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mineru_llama_cpp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINERU_LLAMA_CPP_CONSTS:
        return MINERU_LLAMA_CPP_CONSTS[word]
    if word in MINERU_LLAMA_CPP_FUNCS:
        return MINERU_LLAMA_CPP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINERU_LLAMA_CPP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINERU_LLAMA_CPP_TOKEN.sub(_mineru_llama_cpp_replace, text)
