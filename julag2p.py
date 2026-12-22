"""JulaG2P v1: rule-based, broad transcription (c, j as affricates) of Jula orthography.
Spelling follows Niggli (ed.) 2016. Written tones are kept; none are predicted."""
import re
import unicodedata

VOWELS = set("aeɛioɔu")
CONSONANTS = {
    "b": "b", "c": "tʃ", "d": "d", "f": "f", "g": "ɡ", "h": "h", "j": "dʒ",
    "k": "k", "l": "l", "m": "m", "n": "n", "ɲ": "ɲ", "ŋ": "ŋ", "p": "p",
    "r": "r", "s": "s", "t": "t", "v": "v", "w": "w", "y": "j", "z": "z",
}
TONES = {"\u0300", "\u0301"}   # grave = low, acute = high
NASAL = "\u0303"


def split_letters(word):
    """Turn a word into [letter, tone] pairs."""
    pairs = []
    for ch in unicodedata.normalize("NFD", word.lower()):
        if ch in TONES and pairs and pairs[-1][0] in VOWELS | {"n"}:
            pairs[-1][1] += ch
        elif ch in VOWELS or ch in CONSONANTS:
            pairs.append([ch, ""])
        else:
            raise ValueError(f"Unexpected character {ch!r} in {word!r}")
    return pairs


def transcribe_word(word):
    letters = split_letters(word)
    out, i = [], 0
    while i < len(letters):
        ch, tone = letters[i]
        if ch not in VOWELS:
            out.append(CONSONANTS[ch] + tone)
            i += 1
            continue

        # Collect a run of the same vowel (a, aa, ...)
        tones = [tone]
        i += 1
        while i < len(letters) and letters[i][0] == ch:
            tones.append(letters[i][1])
            i += 1

        # n marks nasality only if no vowel follows it
        nasal = ""
        if (i < len(letters) and letters[i] == ["n", ""]
                and (i + 1 == len(letters) or letters[i + 1][0] not in VOWELS)):
            nasal = NASAL
            i += 1

        if len(tones) == 2 and not tones[1]:    # long vowel, one tone or none
            out.append(ch + nasal + tones[0] + "ː")
        else:                                   # keep each written tone
            out.extend(ch + nasal + t for t in tones)
    return unicodedata.normalize("NFC", "".join(out))


def transcribe(text):
    """Transcribe words; spaces and hyphens are treated as boundaries."""
    text = unicodedata.normalize("NFC", text).replace("'", "").replace("’", "")
    parts = re.split(r"([\s\-]+)", text.strip())
    return "".join(p if i % 2 or not p else transcribe_word(p)
                   for i, p in enumerate(parts))


if __name__ == "__main__":
    tests = {
        "muso": "muso", "jula": "dʒula", "yɔrɔ": "jɔrɔ", "cɛncɛn": "tʃɛ̃tʃɛ̃",
        "kɔnɔ": "kɔnɔ", "kɔlɔn": "kɔlɔ̃", "baara": "baːra", "saan": "sãː",
        "sóo": "sóː", "sóó": "sóó", "soó": "soó", "á": "á", "Ɲinan": "ɲinã",
    }
    failed = 0
    for word, expected in tests.items():
        got = transcribe(word)
        ok = got == unicodedata.normalize("NFC", expected)
        failed += not ok
        print(f"{word:8} -> [{got}]", "OK" if ok else f"EXPECTED {expected}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
