Last updated: 2026-12-20

# مكتبة spello للغة APL

مكتبة spello للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `spello`.

## التثبيت

```
عمار مكتبة تحميل spello
```

أو من داخل مشروعك:

```apl
استورد spello
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `spello`، فلازم تكون متسطبة:

```
pip install spello
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 44، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبيلو_إعداد_إعداد` | `spello.config.Config` | دالة |
| `سبيلو_سيتينجس_لوجليفيل` | `spello.settings.loglevel` | دالة |
| `سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل` | `spello.symspell.symspell.SymSpell` | دالة |
| `سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_إنشاء_ديكتيوناري_فروم_سينتينسيس` | `spello.symspell.symspell.SymSpell.create_dictionary_from_sentences` | دالة |
| `سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_إنشاء_ديكتيوناري_فروم_كلمات` | `spello.symspell.symspell.SymSpell.create_dictionary_from_words` | دالة |
| `سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_إنشاء_ديكتيوناري_ينتري` | `spello.symspell.symspell.SymSpell.create_dictionary_entry` | دالة |
| `سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_جلب_ديكتيوناري_بيانات` | `spello.symspell.symspell.SymSpell.get_dictionary_data` | دالة |
| `سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_جلب_ديليتيس_قائمة` | `spello.symspell.symspell.SymSpell.get_deletes_list` | دالة |
| `سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_جلب_سوجيستيونس` | `spello.symspell.symspell.SymSpell.get_suggestions` | دالة |
| `سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_حمّل_ديكتيوناري_بيانات` | `spello.symspell.symspell.SymSpell.load_dictionary_data` | دالة |
| `سبيلو_سيمسبيل_سيمسبيل_سيم_سبيل_سبيل_كوريكت` | `spello.symspell.symspell.SymSpell.spell_correct` | دالة |
| `سبيلو_فونيم_فونيم_فونيم_موديل` | `spello.phoneme.phoneme.PhonemeModel` | دالة |
| `سبيلو_فونيم_فونيم_فونيم_موديل_إنشاء_فونيم_ديكتيوناري_فروم_سينتينسيس` | `spello.phoneme.phoneme.PhonemeModel.create_phoneme_dictionary_from_sentences` | دالة |
| `سبيلو_فونيم_فونيم_فونيم_موديل_إنشاء_فونيم_ديكتيوناري_فروم_كلمات` | `spello.phoneme.phoneme.PhonemeModel.create_phoneme_dictionary_from_words` | دالة |
| `سبيلو_فونيم_فونيم_فونيم_موديل_جلب_ساونديكس` | `spello.phoneme.phoneme.PhonemeModel.get_soundex` | دالة |
| `سبيلو_فونيم_فونيم_فونيم_موديل_جلب_لاتين_ساونديكس` | `spello.phoneme.phoneme.PhonemeModel.get_latin_soundex` | دالة |
| `سبيلو_فونيم_فونيم_فونيم_موديل_جلب_ينديك_ساونديكس` | `spello.phoneme.phoneme.PhonemeModel.get_indic_soundex` | دالة |
| `سبيلو_فونيم_فونيم_فونيم_موديل_سبيل_كوريكت` | `spello.phoneme.phoneme.PhonemeModel.spell_correct` | دالة |
| `سبيلو_كونتيكست_كونتيكست_جلب_كونتيكست_أزواج` | `spello.context.context.get_context_pairs` | دالة |
| `سبيلو_كونتيكست_كونتيكست_كونتيكست_موديل` | `spello.context.context.ContextModel` | دالة |
| `سبيلو_كونتيكست_كونتيكست_كونتيكست_موديل_إنشاء_موديل_قاموس` | `spello.context.context.ContextModel.create_model_dict` | دالة |
| `سبيلو_كونتيكست_كونتيكست_كونتيكست_موديل_جلب_كوريكتيد_كلمات_طبّق` | `spello.context.context.ContextModel.get_corrected_words_map` | دالة |
| `سبيلو_كونتيكست_كونتيكست_كونتيكست_موديل_جلب_موست_بروبابل_سينتينك` | `spello.context.context.ContextModel.get_most_probable_sentence` | دالة |
| `سبيلو_كونتيكست_كونتيكست_كونتيكست_موديل_كونتيكست_سبيل_كوريكت` | `spello.context.context.ContextModel.context_spell_correct` | دالة |
| `سبيلو_كونتيكست_كونتيكست_ميموري_عنصر` | `spello.context.context.MemoryItem` | دالة |
| `سبيلو_موديل_سبيل_كوريكتيون_موديل` | `spello.model.SpellCorrectionModel` | دالة |
| `سبيلو_موديل_سبيل_كوريكتيون_موديل_ترين` | `spello.model.SpellCorrectionModel.train` | دالة |
| `سبيلو_موديل_سبيل_كوريكتيون_موديل_جلب_حالة` | `spello.model.SpellCorrectionModel.get_state` | دالة |
| `سبيلو_موديل_سبيل_كوريكتيون_موديل_حمّل` | `spello.model.SpellCorrectionModel.load` | دالة |
| `سبيلو_موديل_سبيل_كوريكتيون_موديل_ساف` | `spello.model.SpellCorrectionModel.save` | دالة |
| `سبيلو_موديل_سبيل_كوريكتيون_موديل_سبيل_كوريكت` | `spello.model.SpellCorrectionModel.spell_correct` | دالة |
| `سبيلو_موديل_سبيل_كوريكتيون_موديل_سوجيست` | `spello.model.SpellCorrectionModel.suggest` | دالة |
| `سبيلو_موديل_سبيل_كوريكتيون_موديل_سيمسبيل_ترين` | `spello.model.SpellCorrectionModel.symspell_train` | دالة |
| `سبيلو_موديل_سبيل_كوريكتيون_موديل_ضبط_افتراضي_إعداد` | `spello.model.SpellCorrectionModel.set_default_config` | دالة |
| `سبيلو_موديل_سبيل_كوريكتيون_موديل_ضبط_حالة` | `spello.model.SpellCorrectionModel.set_state` | دالة |
| `سبيلو_موديل_سبيل_كوريكتيون_موديل_فونيم_ترين` | `spello.model.SpellCorrectionModel.phoneme_train` | دالة |
| `سبيلو_موديل_سبيل_كوريكتيون_موديل_كونتيكست_ترين` | `spello.model.SpellCorrectionModel.context_train` | دالة |
| `سبيلو_موديل_سبيل_كوريكتيون_موديل_كونتيكست_سوجيستيون` | `spello.model.SpellCorrectionModel.context_suggestion` | دالة |
| `سبيلو_وتيلس_باتش` | `spello.utils.batch` | دالة |
| `سبيلو_وتيلس_جلب_كلين_نص` | `spello.utils.get_clean_text` | دالة |
| `سبيلو_وتيلس_جلب_نجرامس` | `spello.utils.get_ngrams` | دالة |
| `سبيلو_وتيلس_داميراوليفينشتين` | `spello.utils.dameraulevenshtein` | دالة |
| `سبيلو_وتيلس_سبيل_سوجيستيونس` | `spello.utils.SpellSuggestions` | دالة |
| `سبيلو_وتيلس_مكديرس` | `spello.utils.mkdirs` | دالة |
| `سبيلو_كونتيكست_كونتيكست_MAX_COUNT_الويد` | `spello.context.context.MAX_COUNT_ALLOWED` | ثابت |
| `سبيلو_موديل_كوريكتيد_TEXT` | `spello.model.CORRECTED_TEXT` | ثابت |
| `سبيلو_موديل_كوريكتيونس_DICT` | `spello.model.CORRECTIONS_DICT` | ثابت |
| `سبيلو_موديل_وريجينال_TEXT` | `spello.model.ORIGINAL_TEXT` | ثابت |
