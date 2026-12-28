"""Caption chunker shared by pipeline/render.py (Packet Secrets) and nba/render.py (nba1o1).

Splits one scene's caption text into on-screen chunks (one line each) so that a muted viewer reads it right:
  (a) a negation stays with the words it negates: Turkish negated verbs ("alamaz", "olmadı", "değil", "yok") keep the
      word before them in their chunk, and leading negators ("not", "never", "hiç", "asla") keep the word after them;
  (b) no one-word leftovers: a split that leaves one word alone costs extra, so "THE ROUTER." / 4 words become
      2+2 or 3+2 instead of 3+1;
  (c) split by width: a chunk must fit CAP_MAXW at >= `minsize` px (default 64) in the caption font. Only a single
      word that is wider than that on its own may still shrink;
  (d) no dangling ends: a chunk that ends inside a sentence on a word that needs the next one (article, possessive,
      preposition, conjunction, auxiliary, subject pronoun; Turkish en/bir/ve/ile/her/da/sence/bu/neden...) costs
      extra, so "I SCANNED A | ROUTER" becomes "I SCANNED | A ROUTER".
The split is chosen by a small dynamic program over the whole text (see chunk_words).
Our own code (no third-party source), same licence as the rest of the repository.
"""
import re

PUNCT = (".", ",", "?", ":", "!", ";")
# negators that come BEFORE the word they negate (keep them with the next word)
NEG_BEFORE = {"not", "never", "no", "don't", "doesn't", "didn't", "can't", "cannot", "won't", "isn't", "aren't",
              "wasn't", "weren't", "shouldn't", "wouldn't", "couldn't", "hasn't", "haven't", "hadn't", "without",
              "hiç", "asla", "hiçbir"}
# negators that come AFTER what they negate (keep them with the previous word)
NEG_AFTER = {"değil", "değildi", "değildir", "değiller", "yok", "yoktu", "yoktur", "olmaz"}
# Turkish negated verb endings: -maz/-mez, -madı/-medi, -mıyor/-miyor, -mamalı, -mayacak, -madan, -mamış, -mayın, -masın
_TR_NEG = re.compile(r"(m[ae]z(l[ae]r|d[ıi]|s[ıi]n)?|m[ae]d[ıi](l[ae]r|k|m|n)?|m[ıiuü]yor(lar|du|um|sun)?|m[ae]m[ae]l[ıi]"
                     r"|m[ae]y[ae]c[ae]k(t[ıi]r)?|m[ae]d[ae]n|m[ae]m[ıiuü]ş|m[ae]y[ıi]n(ız)?|m[ae]s[ıi]n|m[ae]y[ıi]p)$")
_TR_NEG_MIN = 5
# fixed word pairs that read wrong when split
KEEP_PAIRS = {("üst", "üste"), ("art", "arda"), ("yan", "yana"), ("in", "a"), ("per", "cent")}  # shorter words ("yaz", "kaz", "midi") are not treated as negated verbs

# (d) words that need the NEXT word: a chunk should not END on one of them (inside a sentence), e.g. "I SCANNED A",
#     "PRESS YOUR ROUTER'S", "THE NAME IS", "MUTOMBO VE", "HER GÜN BİR" (IMPROVEMENTS.md, priority 1, 2026-12-28).
DANGLE_EN = {
    # articles / determiners / possessives / quantifiers
    "the", "a", "an", "your", "my", "its", "his", "her", "our", "their", "this", "that", "these", "those", "every",
    "each", "any", "some", "no", "all", "both", "one", "two", "three", "four", "five", "six", "ten", "more", "most",
    "less", "than", "such", "own", "other", "another", "same",
    # prepositions
    "in", "on", "of", "to", "at", "for", "from", "with", "within", "into", "onto", "over", "under", "by", "about",
    "through", "between", "behind", "after", "before", "via", "per", "like", "across", "around", "against", "toward",
    "towards", "inside", "outside", "near", "past", "up", "off", "as",
    # conjunctions / question words that open a clause
    "and", "or", "but", "so", "if", "when", "while", "because", "where", "which", "who", "whose", "what", "why", "how",
    "then", "until", "unless", "whether", "even", "just", "only", "also", "still", "very", "too", "really",
    # subject pronouns
    "i", "we", "you", "he", "she", "it", "they", "there",
    # auxiliaries / linking verbs and verbs that always take an object or complement
    "is", "are", "was", "were", "be", "been", "being", "am", "do", "does", "did", "has", "have", "had", "can", "could",
    "will", "would", "should", "may", "might", "must", "says", "said", "means", "meant", "becomes", "became", "gets",
    "got", "makes", "made", "sends", "sent", "asks", "asked", "tells", "told", "shows", "showed", "needs", "uses",
    "used", "keeps", "let", "lets", "check", "press", "turn", "type", "open", "run",
    "i'm", "it's", "that's", "there's", "what's", "you're", "we're", "they're", "i've", "you've", "i'd", "you'll",
}
DANGLE_TR = {
    "en", "bir", "çok", "daha", "sence", "oysa", "ve", "ile", "her", "ta", "da", "de", "ki", "ama", "ancak", "fakat",
    "veya", "ya", "yani", "bu", "şu", "o", "neden", "niye", "kaç", "kim", "hangi", "nasıl", "ne", "tam",
    "hem", "sadece", "yalnızca", "bile", "artık", "hâlâ", "hala", "aynı", "ilk", "son",
    "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz", "on", "yüz", "bin", "tek", "birçok", "bazı", "tüm",
    "bütün", "diğer", "öbür", "sonraki", "önceki", "olan", "eden", "yapan", "atan", "alan", "veren", "çünkü", "eğer",
    "sanki", "belki", "üstelik", "hatta",
}
# Turkish adjective-making / genitive endings that want the next noun: "-ki" (sonraki), participles "-dığı/-diği/-duğu",
# genitive "-nın/-nin/-ın/-in/-un/-ün" on longer words ("takımın"), "-an/-en" participles ("yapılan", "faul yiyen")
_TR_ATTR = re.compile(r"(d[ıiuü]ğ[ıiuü]|t[ıiuü]ğ[ıiuü]|[ae]c[ae]ğ[ıi]|[ıiuü]n|y[ae]n|[ıi]l[ae]n|[ae]n)$")
_TR_ATTR_SKIP = {"için", "neden", "sonra", "önce", "zaman", "insan", "meydan", "erken", "beri", "yine"}


DANGLE_W = 1.0


def dangles(w, lang):
    """How much a chunk ENDING on word w (inside a sentence) costs: 0 = fine, 2 = soft, 4 = needs the next word."""
    k = _key(w)
    if not k: return 0
    if lang == "tr":
        if k in DANGLE_TR: return 4
        if (len(k) >= 6 and k not in _TR_ATTR_SKIP and _TR_ATTR.search(k)
                and not re.search(r"[dt][ae]n$", k)): return 1.5        # not the ablative "-dan/-den"
        return 0
    if k in DANGLE_EN: return 4
    if k.endswith(("'s", "’s")): return 4                         # possessive / "it's": "PRESS YOUR ROUTER'S"
    if re.fullmatch(r"\d[\d,.]*", k): return 2                    # a number wants its unit: "WITHIN 10" | "METRES"
    return 0


# Turkish postpositions belong to the word BEFORE them: "iki adımdan | sonra" reads wrong, "hikâyesi | için" too
LEAN_BACK_TR = {"sonra", "önce", "beri", "için", "gibi", "kadar", "göre", "rağmen", "karşı", "doğru", "boyunca", "itibaren",
                "dolayı", "yüzünden", "sayesinde", "değil", "ise"}
_ACRONYM = re.compile(r"[A-Z][A-Z0-9]{1,5}(-[A-Z0-9]+)?")


def border_extra(prev, nxt, lang):
    """Extra cost for a chunk border between words prev | nxt (besides the dangling-end cost)."""
    c = 0.0
    if lang == "tr" and _key(nxt) in LEAN_BACK_TR: c += 3
    p = prev.strip(",.?:!;\"'()…“”‘’")
    if _ACRONYM.fullmatch(p) and nxt[:1].islower(): c += 2      # "IP | addresses", "TCP | handshake", "NBA | maçında"
    if lang == "tr" and re.fullmatch(r"\d[\d,.]*", _key(prev)) and not prev.endswith(PUNCT): c += 2  # "sadece 24 | saniyesi"
    return c


def _key(w):
    return w.lower().strip(",.?:!;\"'()…“”‘’")


def neg_after(w, lang):
    k = _key(w)
    if k in NEG_AFTER: return True
    return lang == "tr" and len(k) >= _TR_NEG_MIN and bool(_TR_NEG.search(k))


def neg_before(w):
    k = _key(w)
    return k in NEG_BEFORE or k.endswith("n't")


SENT_END = (".", "?", "!")


def chunk_words(text, measure, maxw=900, minsize=64, upper=str.upper, lang="en", per=3):
    """Return the caption chunks (lists of words) for one scene's text.

    measure(line, size) -> width in px of `line` in the caption font. Chooses the split with the lowest cost by
    dynamic programming over the whole text: a chunk wider than maxw at minsize px is not allowed (unless it is one
    word), one-word chunks, chunks of per+1 words, splitting a negation from its word and running across punctuation
    all cost extra, so the result reads as whole, positive-or-negative-correct pieces of the sentence.
    """
    words = text.split()
    n = len(words)
    if not n: return []
    # Turkish ordinals ("6. maç", "27. sıra") end in a dot but are not the end of a sentence
    ordinal = [lang == "tr" and bool(re.fullmatch(r"\d+\.", w)) and k < n - 1 for k, w in enumerate(words)]
    ends = lambda k, p=PUNCT: not ordinal[k] and words[k].endswith(p)
    fits_cache = {}

    def fits(a, b, size=minsize):
        if (a, b, size) not in fits_cache:
            fits_cache[(a, b, size)] = measure(" ".join(upper(w) for w in words[a:b]), size) <= maxw
        return fits_cache[(a, b, size)]

    def cost(a, b):  # chunk = words[a:b]
        L = b - a
        if L > per + 1: return None
        if L > 1 and not fits(a, b): return None
        c = 1.0
        if L == 1 and n > 1: c += 6
        if L == per + 1: c += 2
        for k in range(a, b - 1):  # punctuation inside the chunk
            if ends(k, SENT_END): c += 5
            elif ends(k): c += 3
        if L > 1 and not fits(a, b, 76): c += 0.5           # prefer chunks that stay near full size
        if b < n and not ends(b - 1):                      # a border inside a phrase
            c += 1.5                                        # prefer breaking at punctuation
            if neg_before(words[b - 1]): c += 8             # "... NOT" | "WORK"
            if neg_after(words[b], lang): c += 8            # "HÜCUM FAULÜ" | "ALAMAZ"
            if words[b - 1][:1].isupper() and words[b][:1].isupper() and b - 1 > 0:
                c += 4                                      # a name: "SAN" | "ANTONIO", "RANDY" | "SMITH'IN"
            if (_key(words[b - 1]), _key(words[b])) in KEEP_PAIRS: c += 4
            c += DANGLE_W * dangles(words[b - 1], lang)    # "I SCANNED A" | "ROUTER" (needs the next word)
            c += border_extra(words[b - 1], words[b], lang)
        return c

    best = [0.0] + [float("inf")] * n
    back = [0] * (n + 1)
    for b in range(1, n + 1):
        for a in range(max(0, b - per - 1), b):
            if best[a] == float("inf"): continue
            c = cost(a, b)
            if c is not None and best[a] + c < best[b]:
                best[b] = best[a] + c; back[b] = a
    out, b = [], n
    while b > 0:
        a = back[b]; out.append(words[a:b]); b = a
    return out[::-1]


def timed(chunks, dur, lead=0.3):
    """Spread chunks over the scene by character weight (same timing rule the renderers used before)."""
    speak = dur - lead
    weights = [len(" ".join(c)) + 4 for c in chunks]; tot = sum(weights) or 1
    out, t0 = [], 0.0
    for c, wgt in zip(chunks, weights):
        l = wgt / tot * speak; out.append((t0, t0 + l, c)); t0 += l
    return out
