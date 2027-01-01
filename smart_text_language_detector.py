from langdetect import detect, DetectorFactory, LangDetectException

DetectorFactory.seed = 42
texts = [
    "Machine learning is transforming technology.",
    "Bonjour, comment allez-vous?",
    "Hola, ¿cómo estás?"
]
for text in texts:
    try:
        print("Text:", text)
        print("Detected language:", detect(text))
    except LangDetectException:
        print("Language could not be detected")
