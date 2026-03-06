from googletrans import Translator, LANGUAGES

translator = Translator()

def TransLate(text, lang):
    try:
        if lang.lower() in LANGUAGES:
            lang_code = lang.lower()
        else:
            for code, language in LANGUAGES.items():
                if language.lower() == lang.lower():
                    lang_code = code
                    break
            else:
                return "Error: language not found"

        result = translator.translate(text, dest=lang_code)
        return result.text
    except Exception as e:
        return "Error: " + str(e)

def LangDetect(txt):
    try:
        detection = translator.detect(txt)
        return f"Detected(lang={detection.lang}, confidence={detection.confidence})"
    except Exception as e:
        return "Error: " + str(e)

def CodeLang(lang):
    lang = lang.lower()
    if lang in LANGUAGES:
        return LANGUAGES[lang]
    for code, language in LANGUAGES.items():
        if language.lower() == lang:
            return code
    return "Error: language not found"

# -------------------------
txt = "Добрий день. Як справи?"
lang = "en"

print(txt)
print(LangDetect(txt))
print(TransLate(txt, lang))
print(CodeLang("En"))
print(CodeLang("English"))