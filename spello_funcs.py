"""مولّد تلقائياً — مكتبة spello لـ APL.

مكتبة spello للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spello، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPELLO_FUNCS = {
    "سبيلو_إعداد_إعداد": "spello.config.Config",
    "سبيلو_سيتينجس_لوجليفيل": "spello.settings.loglevel",
    "سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل": "spello.symspell.symspell.SymSpell",
    "سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_إنشاء_ديكتيوناري_فروم_سينتينسيس": "spello.symspell.symspell.SymSpell.create_dictionary_from_sentences",
    "سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_إنشاء_ديكتيوناري_فروم_كلمات": "spello.symspell.symspell.SymSpell.create_dictionary_from_words",
    "سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_إنشاء_ديكتيوناري_ينتري": "spello.symspell.symspell.SymSpell.create_dictionary_entry",
    "سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_جلب_ديكتيوناري_بيانات": "spello.symspell.symspell.SymSpell.get_dictionary_data",
    "سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_جلب_ديليتيس_قائمة": "spello.symspell.symspell.SymSpell.get_deletes_list",
    "سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_جلب_سوجيستيونس": "spello.symspell.symspell.SymSpell.get_suggestions",
    "سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_حمّل_ديكتيوناري_بيانات": "spello.symspell.symspell.SymSpell.load_dictionary_data",
    "سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_سبيل_كوريكت": "spello.symspell.symspell.SymSpell.spell_correct",
    "سبيلو_فونيم_فونيم_فونيم_موديل": "spello.phoneme.phoneme.PhonemeModel",
    "سبيلو_فونيم_فونيم_فونيم_موديل_إنشاء_فونيم_ديكتيوناري_فروم_سينتينسيس": "spello.phoneme.phoneme.PhonemeModel.create_phoneme_dictionary_from_sentences",
    "سبيلو_فونيم_فونيم_فونيم_موديل_إنشاء_فونيم_ديكتيوناري_فروم_كلمات": "spello.phoneme.phoneme.PhonemeModel.create_phoneme_dictionary_from_words",
    "سبيلو_فونيم_فونيم_فونيم_موديل_جلب_ساونديكس": "spello.phoneme.phoneme.PhonemeModel.get_soundex",
    "سبيلو_فونيم_فونيم_فونيم_موديل_جلب_لاتين_ساونديكس": "spello.phoneme.phoneme.PhonemeModel.get_latin_soundex",
    "سبيلو_فونيم_فونيم_فونيم_موديل_جلب_ينديك_ساونديكس": "spello.phoneme.phoneme.PhonemeModel.get_indic_soundex",
    "سبيلو_فونيم_فونيم_فونيم_موديل_سبيل_كوريكت": "spello.phoneme.phoneme.PhonemeModel.spell_correct",
    "سبيلو_كونتيكست_كونتيكست_جلب_كونتيكست_أزواج": "spello.context.context.get_context_pairs",
    "سبيلو_كونتيكست_كونتيكست_كونتيكست_موديل": "spello.context.context.ContextModel",
    "سبيلو_كونتيكست_كونتيكست_كونتيكست_موديل_إنشاء_موديل_قاموس": "spello.context.context.ContextModel.create_model_dict",
    "سبيلو_كونتيكست_كونتيكست_كونتيكست_موديل_جلب_كوريكتيد_كلمات_طبّق": "spello.context.context.ContextModel.get_corrected_words_map",
    "سبيلو_كونتيكست_كونتيكست_كونتيكست_موديل_جلب_موست_بروبابل_سينتينك": "spello.context.context.ContextModel.get_most_probable_sentence",
    "سبيلو_كونتيكست_كونتيكست_كونتيكست_موديل_كونتيكست_سبيل_كوريكت": "spello.context.context.ContextModel.context_spell_correct",
    "سبيلو_كونتيكست_كونتيكست_ميموري_عنصر": "spello.context.context.MemoryItem",
    "سبيلو_موديل_سبيل_كوريكتيون_موديل": "spello.model.SpellCorrectionModel",
    "سبيلو_موديل_سبيل_كوريكتيون_موديل_ترين": "spello.model.SpellCorrectionModel.train",
    "سبيلو_موديل_سبيل_كوريكتيون_موديل_جلب_حالة": "spello.model.SpellCorrectionModel.get_state",
    "سبيلو_موديل_سبيل_كوريكتيون_موديل_حمّل": "spello.model.SpellCorrectionModel.load",
    "سبيلو_موديل_سبيل_كوريكتيون_موديل_ساف": "spello.model.SpellCorrectionModel.save",
    "سبيلو_موديل_سبيل_كوريكتيون_موديل_سبيل_كوريكت": "spello.model.SpellCorrectionModel.spell_correct",
    "سبيلو_موديل_سبيل_كوريكتيون_موديل_سوجيست": "spello.model.SpellCorrectionModel.suggest",
    "سبيلو_موديل_سبيل_كوريكتيون_موديل_سيمسبيل_ترين": "spello.model.SpellCorrectionModel.symspell_train",
    "سبيلو_موديل_سبيل_كوريكتيون_موديل_ضبط_افتراضي_إعداد": "spello.model.SpellCorrectionModel.set_default_config",
    "سبيلو_موديل_سبيل_كوريكتيون_موديل_ضبط_حالة": "spello.model.SpellCorrectionModel.set_state",
    "سبيلو_موديل_سبيل_كوريكتيون_موديل_فونيم_ترين": "spello.model.SpellCorrectionModel.phoneme_train",
    "سبيلو_موديل_سبيل_كوريكتيون_موديل_كونتيكست_ترين": "spello.model.SpellCorrectionModel.context_train",
    "سبيلو_موديل_سبيل_كوريكتيون_موديل_كونتيكست_سوجيستيون": "spello.model.SpellCorrectionModel.context_suggestion",
    "سبيلو_وتيلس_باتش": "spello.utils.batch",
    "سبيلو_وتيلس_جلب_كلين_نص": "spello.utils.get_clean_text",
    "سبيلو_وتيلس_جلب_نجرامس": "spello.utils.get_ngrams",
    "سبيلو_وتيلس_داميراوليفينشتين": "spello.utils.dameraulevenshtein",
    "سبيلو_وتيلس_سبيل_سوجيستيونس": "spello.utils.SpellSuggestions",
    "سبيلو_وتيلس_مكديرس": "spello.utils.mkdirs",
}

SPELLO_CONSTS = {
    "سبيلو_كونتيكست_كونتيكست_MAX_COUNT_الويد": "spello.context.context.MAX_COUNT_ALLOWED",
    "سبيلو_موديل_كوريكتيد_TEXT": "spello.model.CORRECTED_TEXT",
    "سبيلو_موديل_كوريكتيونس_DICT": "spello.model.CORRECTIONS_DICT",
    "سبيلو_موديل_وريجينال_TEXT": "spello.model.ORIGINAL_TEXT",
}

IMPORT_MODULES = ['spello', 'spello.config', 'spello.context.context', 'spello.model', 'spello.phoneme.phoneme', 'spello.settings', 'spello.symspell.symspell', 'spello.utils']
IMPORT_CHECK = r"(?<![\w.])(?:spello)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPELLO_HELP = [
    "# spello - مكتبة spello للغة APL",
]

_SPELLO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spello_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPELLO_CONSTS:
        return SPELLO_CONSTS[word]
    if word in SPELLO_FUNCS:
        return SPELLO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPELLO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPELLO_TOKEN.sub(_spello_replace, text)
