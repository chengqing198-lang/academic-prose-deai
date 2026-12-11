#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Standalone DualScaleWMBE v1 cognitive prose scorer & Gate-0 fact-conservation CLI (v2.3).

Aligned with HoloCadence-1D (paper-ai-detector v2.2.0) across English (`en`),
Chinese (`zh`), and Bilingual (`zh-en`) scientific manuscripts:
  - 100% Bit-Exact English Invariance: pure-English inputs (`not has_cjk`) execute
    the unmodified v2.2 code path with 0.0 numerical drift.
  - Native Chinese & Bilingual Support (`|Sigma|_ZH = 48` 2.35-char/word prosodic
    parity, 2-hanzi entity-bigram DAG sink grounding, Chinese hollow-tail & bare-
    demonstrative detection, and bilingual Gate-0 quantity/unit/citation conservation).
  - Pure-stdlib `.docx` (Word XML + OMML math) ingestion alongside `.md/.tex/.txt/.pdf`.
"""

from __future__ import annotations

import argparse
from collections import Counter
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
import re
import statistics
import sys
import xml.etree.ElementTree as ET
import zipfile

try:
    import numpy as np
    HAS_NUMPY = True
except ImportError:
    np = None  # type: ignore[assignment]
    HAS_NUMPY = False

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"

VOCAB_RAW = json.loads((ASSETS / "vocab.json").read_text(encoding="utf-8"))
VOCAB = {k: frozenset(v) for k, v in VOCAB_RAW.items()}
CALIBRATION = json.loads((ASSETS / "calibration.json").read_text(encoding="utf-8"))

GENERIC = frozenset(
    """overall these findings highlight highlights highlighted importance important
    broader broad implications insights insight future research work collectively together results
    finding findings conclusion study studies demonstrates significant significance framework approach
    contributes understanding further avenues potential notable interesting context evidence taken
    provide provides suggest suggests observations reported illustrate illustrates valuable remarkable
    observed obtained given using used revealed showed general""".split()
)
EXCLUDED = VOCAB["CLOSED"] | VOCAB["VERBS"] | VOCAB["STOP"] | GENERIC

WORD = re.compile(r"(?:[^\W\d_]|\d+(?:[.,]\d+)*)+")
ASCII_WORD_RE = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")
TOKEN = re.compile(WORD.pattern + r"|[^\s]")
ENDS = re.compile(
    r"""(?P<protected>(?i:\b(?:et\s+al|figs?|eqs?|sec|vs|cf|ca|approx|spp?|var|dr|prof|no)\.|\b(?:i\.e\.|e\.g\.))|\b[A-Z]\.(?=\s+[A-Z][a-z])|(?<=\d)\.(?=\d))|(?P<end>[.!?]+(?:["'”’)\]]+)?(?=\s|$))"""
)
BRIDGE = re.compile(
    r"^(?:(?:and|but|yet|so|because|although|though|while|whereas|however|therefore|thus|hence|moreover|nevertheless|furthermore|consequently|instead|similarly|conversely|meanwhile|also|not\s+least|admittedly|even\s+so|all\s+told|by\s+comparison)\b|for (?:example|instance|this reason)\b|as a result\b|in (?:contrast|addition|particular|step)\b|on the other hand\b|that is\b)",
    re.I,
)
BARE_PRONOUN_VERB = re.compile(
    r"^(?:this|these|those|it|such)\s+(?:is|are|was|were|has|have|had|can|could|will|would|may|might|must|should|shows?|showed|indicates?|indicated|suggests?|suggested|demonstrates?|demonstrated|implies?|implied|reveals?|revealed|means?|meant|reduces?|reduced|increases?|increased|drives?|drove|causes?|caused|makes?|made|allows?|allowed|prevents?|prevented|confirms?|confirmed|proves?|proved|highlights?|underscores?|reflects?|explains?|accounts?)\b",
    re.I,
)
PRONOUN = re.compile(r"^(?:this|these|those|it|such|they|that|he|she)\b", re.I)
HOLLOW = re.compile(
    r"^(?:overall|collectively|taken together|in conclusion|in summary|to summarize|all in all|together[, ]|these (?:results|findings|observations)\s+(?:highlight|underscore|demonstrate|provide|offer|suggest|show\s+the\s+importance))",
    re.I,
)
NUMBER = re.compile(r"(?<!\d)[+−-]?\d+(?:[.,]\d+)*(?:[eE][+−-]?\d+)?(?:\s*[%‰])?")
NOMINAL = re.compile(r"(?:tion|sion|ment|ness|ity|ance|ence)$")
PARTICIPLE = re.compile(r"""(?:^|[,;:—–])\s*["'“‘(]*\b[a-z]+ing\b""", re.I)

# CJK / Bilingual constants aligned 1:1 with HoloCadence-1D v2.2.0 (`cjk_tokenizer.py`)
CJK_CHAR_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
CJK_RUN_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]+")
ENDS_BILINGUAL = re.compile(
    r"""(?P<protected>(?i:\b(?:et\s+al|figs?|eqs?|sec|vs|cf|ca|approx|spp?|var|dr|prof|no)\.|\b(?:i\.e\.|e\.g\.))|\b[A-Z]\.(?=\s+[A-Z][a-z])|(?<=\d)\.(?=\d))|(?P<end>[。！？!?]+(?:["'”’）)\]】》]+)?|[.]+(?:["'”’)\]]+)?(?=\s|$|[\u3400-\u4dbf\u4e00-\u9fff]))"""
)
ZH_STOP_CHARS = frozenset(
    "的了在是和与及或而但又也都很更最被把对从向往于由随按依根通基借围沿这那其该此每各某何谁什哪儿里上下左右内外中前后间之者所非不没无未已曾将要会能可应该须得着过地为以并则即若虽因故乃且"
)
ZH_GENERIC_BIGRAMS = frozenset({
    "重要", "意义", "价值", "综上", "所述", "总而", "言之", "总体", "而言",
    "总的", "来看", "归根", "结底", "由此", "可见", "值得", "注意", "需要",
    "指出", "不可", "否认", "提供", "支撑", "奠定", "基础", "具有", "表明",
    "显示", "说明", "研究", "本文", "我们", "分析", "结果", "发现", "方面",
})
ZH_BRIDGE = re.compile(
    r"^(?:然而|但是|不过|相反|反之|相比之下|相较而言|即便如此|尽管如此|诚然|不可否认|因此|因而|故而|由此|据此|同时|此外|另外|与此同时|不仅如此|一方面|另一方面|例如|比如|换言之|具体而言|进一步(?:地|而言)?)"
)
ZH_BARE_PRONOUN_VERB = re.compile(
    r"^(?:这|这些|该结果|这一结果|上述结果|该发现|这一发现|上述发现|该现象|这种现象|它|它们)\s*(?:表明|显示|说明|意味着|印证|证实|揭示|反映|体现|导致|使得|凸显|彰显|是|为)"
)
ZH_PRONOUN = re.compile(
    r"^(?:这(?:一|些|种|类)?(?=(?:表明|显示|说明|意味着|结果|发现|现象))|该(?:结果|发现|现象)|上述(?:结果|发现|研究)|它(?:们)?)"
)
ZH_HOLLOW = re.compile(
    r"^(?:综上所述|总而言之|总体而言|总的来看|归根结底|(?:上述|这些|本)(?:结果|研究|发现|工作)[^。！？]{0,24}(?:具有(?:重要|深远)|提供(?:了)?(?:重要|有力|宝贵|坚实)|奠定(?:了)?坚实|彰显|凸显))"
)
ZH_RESULTATIVE_TAIL = re.compile(r"[，,]\s*(?:从而|进而|以此|借此|并进一步)")
ZH_SUBORDINATE = re.compile(r"(?:虽然|尽管|即使|即便|如果|倘若|一旦|除非|因为|由于|鉴于|既然|无论|不管|相较于)")
ZH_PREP = re.compile(r"(?:对于|针对|关于|通过|基于|依托|借助|围绕|按照|依据|根据|随着)")

FEATURES = (
    "unbridged_transition_rate",
    "anaphoric_ambiguity_rate",
    "micro_staccato_burst",
    "micro_rhythm_alternation",
    "intra_sentence_decoding_load",
    "macro_retrieval_surprise",
    "recency_slot_pollution",
    "macro_block_continuity",
    "dag_sink_grounding",
)
HEADS = {
    "regressions": "wmbe_v1_regression_risk",
    "gaze_ms_word": "wmbe_v1_gaze_duration_load",
}

# Gate-0 conservation regexes (pure English)
QUANTITY = re.compile(
    r"(?<![\w.])[−-]?\d+(?:[,.]\d+)*(?:\s*(?:[%‰]|°[CF]\b|(?:kg|mg|µm|μm|nm|mm|cm|km|mV|Hz|kHz|MHz|GHz|mL|ms|kPa|MPa|m/s|km/h|pp|ha)\b))?(?!\w)",
    re.I,
)
CITE = re.compile(
    r"\[\s*\d+(?:\s*[,–−-]\s*\d+)*\s*\]|\\cite[a-zA-Z*]*\{[^}]+\}|\b[A-Z][A-Za-zÀ-ž-]+\s+et\s+al\.,?\s*\(?\d{4}[a-z]?"
)
AUTHOR_CITE = re.compile(
    r"\((?:[A-Z][^()\n]{0,65}?,?\s+(?:19|20)\d{2}[a-z]?)(?:;\s*[^()\n]{2,65}?(?:19|20)\d{2}[a-z]?)*\)"
)
UNIT_BINDING = re.compile(
    r"(?<![\w.])([+−-]?\d+(?:[,.]\d+)*(?:[eE][+−-]?\d+)?)\s*"
    r"(kilomet(?:er|re)s?|met(?:er|re)s?|centimet(?:er|re)s?|millimet(?:er|re)s?|"
    r"kilograms?|grams?|hectares?|ha|pp|feet|foot|ft|miles?|pounds?|lbs?|hours?|minutes?|seconds?|"
    r"years?|days?|degrees?|percent|MHz|GHz|kHz|Hz|MPa|kPa|Pa|mV|mL|mg|kg|"
    r"km|cm|mm|nm|[µμ]m|m|s|h)(?![A-Za-z])"
    r"((?:[/·](?:s|m|h|kg|cm|km|yr|dec|word|tok)|[²³]|\^[23])*)",
    re.I,
)
STAT_SIGN = re.compile(r"\b[pP]\s*(<=|>=|≤|≥|=|<|>|\\le|\\ge)\s*(0?\.\d+(?:[eE][+−-]?\d+)?)", re.I)

# Bilingual Gate-0 extensions (used ONLY when has_cjk is True)
ZH_UNIT_LIST = r"(?:平方千米|平方公里|千米|公里|厘米|毫米|微米|纳米|公顷|米|个百分点|百分点|万人|亿元|万元|元|年|天|小时|分钟|秒)"
QUANTITY_BILINGUAL = re.compile(
    r"(?<![A-Za-z0-9_.])[−-]?\d+(?:[,.]\d+)*(?:\s*(?:[%‰℃]|°[CF]|"
    + ZH_UNIT_LIST
    + r"|(?:kg|mg|µm|μm|nm|mm|cm|km|mV|Hz|kHz|MHz|GHz|mL|ms|kPa|MPa|m/s|km/h|pp|ha)\b))?(?![A-Za-z0-9_])",
    re.I,
)
UNIT_BINDING_ZH = re.compile(
    r"(?<![A-Za-z0-9_.])([+−-]?\d+(?:[,.]\d+)*(?:[eE][+−-]?\d+)?)\s*("
    + ZH_UNIT_LIST
    + r"|℃|°[CF]|[%‰])"
)
ZH_AUTHOR_CITE = re.compile(
    r"[（(][^()（）\n]{1,48}?[,，]\s*(?:19|20)\d{2}[a-z]?(?:[;；]\s*[^()（）\n]{1,48}?[,，]\s*(?:19|20)\d{2}[a-z]?)*\s*[）)]"
)


def has_cjk(text: str) -> bool:
    return bool(CJK_CHAR_RE.search(text))


def cjk_ratio(text: str) -> float:
    if not text:
        return 0.0
    n_cjk = len(CJK_CHAR_RE.findall(text))
    if n_cjk == 0:
        return 0.0
    n_ascii = len(ASCII_WORD_RE.findall(text))
    cjk_w = n_cjk / 2.35
    return cjk_w / max(cjk_w + n_ascii, 1.0)


def is_substantial_cjk(text: str, min_ratio: float = 0.15) -> bool:
    """True for genuine Chinese or bilingual prose; False for an English paper citing a 2-char CJK gloss."""
    return cjk_ratio(text) >= min_ratio


def effective_word_count_cjk(text: str) -> int:
    cjk_n = len(CJK_CHAR_RE.findall(text))
    asc_n = len(ASCII_WORD_RE.findall(text))
    return max(1, int(round(cjk_n / 2.35)) + asc_n)


def extract_cjk_terms(sent: str) -> tuple[str, ...]:
    found: list[str] = []
    for run in CJK_RUN_RE.findall(sent):
        # Split on high-frequency function characters to isolate content runs
        sub_runs = [seg for seg in re.split(r"[的了在是和与及或而但又也都很更最被把对从向往于由这那其该此不没无为以并则即]", run) if len(seg) >= 2]
        for seg in sub_runs:
            for i in range(len(seg) - 1):
                bg = seg[i : i + 2]
                if bg not in ZH_GENERIC_BIGRAMS and not any(ch in ZH_STOP_CHARS for ch in bg):
                    found.append(bg)
    for w in ASCII_WORD_RE.findall(sent.lower()):
        if len(w) >= 3 and w not in EXCLUDED:
            found.append(w)
    return tuple(dict.fromkeys(found))


def split_sentences(text: str):
    start = 0
    for match in ENDS.finditer(text):
        if match.lastgroup == "end":
            part = text[start : match.end()].strip()
            start = match.end()
            if WORD.search(part):
                yield part
    tail = text[start:].strip()
    if WORD.search(tail):
        yield tail


def split_sentences_bilingual(text: str):
    if not is_substantial_cjk(text):
        yield from split_sentences(text)
        return
    start = 0
    for match in ENDS_BILINGUAL.finditer(text):
        if match.lastgroup == "end":
            part = text[start : match.end()].strip()
            start = match.end()
            if WORD.search(part) or CJK_CHAR_RE.search(part):
                yield part
    tail = text[start:].strip()
    if WORD.search(tail) or CJK_CHAR_RE.search(tail):
        yield tail


@lru_cache(maxsize=32768)
def count_syllables(word: str) -> int:
    w = re.sub("[^a-z]", "", word.lower())
    groups = len(re.findall("[aeiouy]+", w))
    if w.endswith("e") and not re.search("[^aeiouy]le$", w):
        groups -= 1
    return max(1, groups)


def read_docx_text(path: Path) -> str:
    """Pure-stdlib .docx reader preserving paragraph breaks and OMML math text."""
    paras: list[str] = []
    with zipfile.ZipFile(path) as zf:
        if "word/document.xml" not in zf.namelist():
            return ""
        root = ET.fromstring(zf.read("word/document.xml"))
    for elem in root.iter():
        tag = elem.tag.rsplit("}", 1)[-1]
        if tag == "p":
            chunks = [
                sub.text
                for sub in elem.iter()
                if sub.tag.rsplit("}", 1)[-1] in ("t", "delText") and sub.text
            ]
            line = "".join(chunks).strip()
            if line:
                paras.append(line)
    return "\n\n".join(paras)


def extract_clean_prose(raw_text: str, suffix: str = ".md") -> str:
    """Strip LaTeX preamble/commands, code fences, and Markdown tables before prose scoring."""
    s = raw_text
    is_zh = is_substantial_cjk(s)
    if suffix.lower() == ".tex":
        m_doc = re.search(r"\\begin\{document\}(.*?)\\end\{document\}", s, flags=re.S)
        if m_doc:
            s = m_doc.group(1)
        s = re.sub(r"(?m)^\s*%.*$", "", s)
        s = re.sub(r"\\begin\{(?:table|tabular|longtable|figure|equation|align)\*?\}.*?\\end\{(?:table|tabular|longtable|figure|equation|align)\*?\}", "\n\n", s, flags=re.S)
        s = re.sub(r"\\(?:maketitle|clearpage|newpage|hrule|vspace\{[^}]*\}|bibliographystyle\{[^}]*\}|bibliography\{[^}]*\})", "\n\n", s)
        s = re.sub(r"\\(?:section|subsection|subsubsection)\*?\{[^}]*\}", "\n\n", s)
        s = re.sub(r"\\cite[a-zA-Z*]*\{[^}]*\}", "", s)
        s = re.sub(r"\\(?:textbf|textit|emph|texttt|url)\{([^{}]*)\}", r"\1", s)
        s = re.sub(r"\\href\{[^}]*\}\{([^{}]*)\}", r"\1", s)
        s = s.replace("~", " ").replace(r"\,", " ").replace("---", " — ").replace("--", "–")
        s = re.sub(r"\$([^$]+)\$", r"\1", s)
    else:
        s = re.sub(r"\A---\n.*?\n---\n", "", s, flags=re.S)
        s = re.sub(r"```.*?```", "\n\n", s, flags=re.S)
        s = re.sub(r"\$\$.*?\$\$", "\n\n", s, flags=re.S)

        if is_zh:
            s = re.sub(
                r"(?im)^#{1,3}\s*(?:references|bibliography|works\s+cited|declarations|acknowledg(?:e)?ments?|competing\s+interests?|author\s+contributions?|data\s+and\s+code\s+availability|funding|参考文献|致谢|利益冲突声明|作者贡献(?:声明)?|数据(?:与代码)?可用性(?:声明)?|生成式人工智能使用声明|基金资助)\b.*\Z",
                "",
                s,
                flags=re.S,
            )
        else:
            s = re.sub(
                r"(?im)^#{1,3}\s+(?:references|bibliography|works\s+cited|declarations|acknowledg(?:e)?ments?|competing\s+interests?|author\s+contributions?|data\s+and\s+code\s+availability|funding)\b.*\Z",
                "",
                s,
                flags=re.S,
            )

        kept_blocks: list[str] = []
        after_pipe_table = False
        for raw_block in re.split(r"\n\s*\n", s):
            blk = raw_block.strip()
            if not blk:
                continue
            lines_blk = [ln.strip() for ln in blk.splitlines() if ln.strip()]
            if lines_blk and all(ln.startswith("|") and ln.endswith("|") for ln in lines_blk):
                after_pipe_table = True
                continue
            if re.match(r"^#{1,6}\s+", blk) and len(lines_blk) == 1:
                after_pipe_table = False
                continue
            if re.match(r"^!\[[^\]]*\]\([^)]+\)$", blk):
                after_pipe_table = False
                continue
            plain_blk = blk.replace("**", "").replace("*", "").strip()
            if after_pipe_table and re.match(
                r"^(?:Notes?:|Entries\s+give\b|Values\s+(?:give|show|represent)\b|Source:|See\s+Tables?\b|Abbreviations?:|注[:：]|数据来源[:：])",
                plain_blk,
                re.I,
            ):
                after_pipe_table = False
                continue
            after_pipe_table = False
            if re.match(r"^(?:Figs?\.|Figures?|Tables?|Extended\s+Data\s+(?:Fig\.|Figure|Table)|Supplementary\s+(?:Fig\.|Figure|Table)|(?:附)?[图表])\s*S?\d+[a-z]?[.:： ]", plain_blk, re.I):
                continue
            if re.search(r"\b(?:ORCID:|E-?mail:|Corresponding\s+author)\b|通讯作者[:：]", plain_blk, re.I):
                continue
            if re.match(r"^[a-z]\s+[A-Z].*(?:University|Institute|Laboratory|Center|Centre|Department|Academy|College|School|Hospital)\b", plain_blk) and len(plain_blk.split()) <= 40:
                continue
            if re.match(r"^\d+\.\s+", plain_blk) and re.search(r"\bdoi:|https?://doi\.org/", plain_blk, re.I):
                continue
            if re.match(r"^(?:Funding|Competing\s+interests|Author\s+contributions|Data\s+and\s+code\s+availability|Declaration\s+of\s+generative\s+AI)\.", plain_blk, re.I):
                continue
            kept_blocks.append(blk)

        s = "\n\n".join(kept_blocks)
        s = re.sub(r"(?m)^\|.*\|[ \t]*$", "", s)
        s = re.sub(r"(?m)^#{1,6}\s+.*$", "\n\n", s)
        s = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", s)
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        s = re.sub(r"`([^`]+)`", r"\1", s)
        s = s.replace("**", "").replace("*", "")
    return s


def read_manuscript_prose(path: Path) -> tuple[str, str]:
    """Return (raw_text, cleaned_prose_paragraphs)."""
    suf = path.suffix.lower()
    if suf == ".pdf":
        import pymupdf
        with pymupdf.open(str(path)) as doc:
            raw = "\n\n".join(pg.get_text("text") for pg in doc)
        return raw, raw
    if suf == ".docx":
        raw = read_docx_text(path)
        return raw, extract_clean_prose(raw, ".md")
    raw = path.read_text(encoding="utf-8", errors="replace")
    return raw, extract_clean_prose(raw, path.suffix)


def _channels(s: str) -> list[float]:
    words = WORD.findall(s)
    n = max(1, len(words))
    lower = [w.lower() for w in words]
    chain = run = pairs = depth = 0
    for t in TOKEN.findall(s.lower()):
        noun = (
            any(c.isalpha() for c in t)
            and t not in VOCAB["CLOSED"]
            and t not in VOCAB["VERBS"]
            and not t.endswith("ed")
            and (not t.endswith("es") or t in VOCAB["ES_NOUNS"])
        )
        run = run + 1 if noun else 0
        chain = max(chain, run)
        if t == "(":
            depth += 1
        if t == ")" and depth:
            pairs += 1
            depth -= 1
    nom = sum(len(w) >= 7 and bool(NOMINAL.search(w)) for w in lower) + len(PARTICIPLE.findall(s))
    acr = sum(w.isupper() and sum(c.isalpha() for c in w) >= 2 for w in words)
    return [
        n / 25.0,
        float(n <= 16),
        0.0,
        sum(map(len, words)) / (7.0 * n),
        chain / 5.0,
        nom / n,
        20.0 * len(re.findall("[,;—–]", s)) / n,
        20.0 * (len(NUMBER.findall(s)) + pairs) / n,
        20.0 * acr / n,
        20.0 * sum(w in VOCAB["SUBORDINATE"] for w in lower) / n,
        20.0 * sum(w in VOCAB["PREPOSITIONS"] for w in lower) / n,
        0.0,
    ]


def _channels_cjk(s: str, nw: int) -> list[float]:
    n = max(1, nw)
    de_spans = [len(m.group(1)) for m in re.finditer(r"([\u3400-\u9fff]{2,})的", s)]
    max_mod_words = (max(de_spans) / 2.35) if de_spans else 1.0
    nom = len(re.findall(r"[\u3400-\u9fff][化性度率力]", s)) + len(ZH_RESULTATIVE_TAIL.findall(s))
    pairs = min(s.count("(") + s.count("（"), s.count(")") + s.count("）"))
    acr = sum(w.isupper() and len(w) >= 2 for w in ASCII_WORD_RE.findall(s))
    punct = len(re.findall(r"[,;—–，；——]", s))
    sub_cnt = len(ZH_SUBORDINATE.findall(s))
    prep_cnt = len(ZH_PREP.findall(s))
    return [
        n / 25.0,
        float(n <= 16),
        0.0,
        0.85,
        max_mod_words / 5.0,
        nom / n,
        20.0 * punct / n,
        20.0 * (len(NUMBER.findall(s)) + pairs) / n,
        20.0 * acr / n,
        20.0 * sub_cnt / n,
        20.0 * prep_cnt / n,
        0.0,
    ]


@lru_cache(maxsize=1)
def _encoder_weights():
    if not HAS_NUMPY or not (ASSETS / "encoder.npz").exists():
        return None
    with np.load(ASSETS / "encoder.npz", allow_pickle=False) as fh:
        return {k: fh[k] for k in fh}


def _learned_state_variation(sequence: list[str], is_cjk_doc: bool = False) -> float:
    w = _encoder_weights()
    chs_list = (
        [_channels_cjk(s, effective_word_count_cjk(s)) for s in sequence]
        if is_cjk_doc
        else [_channels(s) for s in sequence]
    )
    if w is None or len(sequence) < 2:
        diffs = [
            sum(abs(chs_list[i][k] - chs_list[i - 1][k]) for k in range(len(chs_list[0]))) / len(chs_list[0])
            for i in range(1, len(chs_list))
        ]
        means = [sum(abs(x) for x in row) / len(row) for row in chs_list]
        chg = statistics.fmean(diffs)
        return chg / (chg + statistics.fmean(means) + 1e-8)

    erf_vec = np.vectorize(math.erf, otypes=[float])
    x = np.asarray(chs_list, dtype=np.float32).T.copy()
    n = np.rint(25.0 * x[0])
    x[2, 1:] = np.diff(n) / (n[1:] + n[:-1] + 1.0)
    x[11] = np.linspace(0.0, 1.0, len(sequence))
    x = (x - w["mean"]) / w["scale"]
    h = w["projection.weight"][:, :, 0] @ x + w["projection.bias"][:, None]
    for i, dilation in enumerate((1, 2, 4, 8, 16)):
        key = f"blocks.{i}."
        filt = w[key + "conv.weight"]
        z = filt[:, :, 1] @ h + w[key + "conv.bias"][:, None]
        if dilation < h.shape[1]:
            z[:, dilation:] += filt[:, :, 0] @ h[:, :-dilation]
            z[:, :-dilation] += filt[:, :, 2] @ h[:, dilation:]
        scale = w[key + "norm.weight"] / np.sqrt(w[key + "norm.running_var"] + 1e-5)
        z = (z - w[key + "norm.running_mean"][:, None]) * scale[:, None] + w[key + "norm.bias"][:, None]
        h = h + (0.5 * z * (1.0 + erf_vec(z / math.sqrt(2.0)))).astype(np.float32)
    change = float(np.abs(np.diff(h, axis=1)).mean())
    return change / (change + float(np.abs(h).mean()) + 1e-8)


def _quantile_iqr(lengths: list[int]) -> float:
    if not lengths:
        return 0.0
    if HAS_NUMPY:
        q25, q75 = np.quantile(np.asarray(lengths, dtype=float), [0.25, 0.75])
        return float(q75 - q25)
    s = sorted(lengths)
    n = len(s)
    return float(s[min(n - 1, int(0.75 * (n - 1)))] - s[int(0.25 * (n - 1))])


def evaluate_prose_text(prose_text: str) -> dict:
    """Compute DualScaleWMBE v1 profile + actionable paragraph/sentence diagnostics.
    Bit-exact invariant on pure-English inputs (including English papers with isolated CJK glosses);
    natively supports Chinese & bilingual prose (`|Sigma|_ZH=48` parity).
    """
    is_cjk_doc = is_substantial_cjk(prose_text)
    terms, bridges, pronouns, bare_pronouns, hollow_flags = [], [], [], [], []
    lengths: list[int] = []
    decoding: list[float] = []
    slices: list[tuple[int, int]] = []
    sequence: list[str] = []
    hollow_paragraphs: list[dict] = []
    ungrounded_paragraphs: list[dict] = []

    para_idx = 0
    for paragraph in re.split(r"\n\s*\n", prose_text):
        p_sents = list(split_sentences_bilingual(paragraph) if is_cjk_doc else split_sentences(paragraph))
        if not p_sents:
            continue
        if is_cjk_doc:
            if len(p_sents) == 1 and effective_word_count_cjk(p_sents[0]) < 5 and not p_sents[0].endswith(("。", "！", "？", ".", "!", "?")):
                continue
        else:
            if len(p_sents) == 1 and len(WORD.findall(p_sents[0])) < 6 and not p_sents[0].endswith((".", "!", "?")):
                continue
        para_idx += 1
        start = len(sequence)
        for sent in p_sents:
            if is_cjk_doc:
                nw = effective_word_count_cjk(sent)
                unique = extract_cjk_terms(sent)
                first = sent.lstrip(" \t\n\"'“‘([（【")
                is_br = bool(ZH_BRIDGE.match(first)) or bool(BRIDGE.match(first))
                is_pr = bool(ZH_PRONOUN.match(first)) or bool(PRONOUN.match(first))
                is_bp = bool(ZH_BARE_PRONOUN_VERB.match(first)) or bool(BARE_PRONOUN_VERB.match(first))
                is_hol = bool(ZH_HOLLOW.match(first)) or bool(HOLLOW.match(first)) or (len(unique) == 0)
                c = _channels_cjk(sent, nw)
                clauses = len(re.findall(r"[,;，；]", sent))
                sub_cnt = len(ZH_SUBORDINATE.findall(sent))
                decoding.append(
                    statistics.fmean([
                        min(1.0, c[4] / 2.0),
                        min(1.0, clauses / 4.0),
                        min(1.0, sub_cnt * 6.0 / nw),
                        0.55,
                        0.50,
                        min(1.0, nw / 45.0),
                    ])
                )
            else:
                words = WORD.findall(sent.lower())
                if not words:
                    continue
                possible = [w for w in words if len(w) >= 3 and w not in EXCLUDED and any(c.isalpha() for c in w)]
                unique = tuple(dict.fromkeys(possible))
                first = sent.lstrip(" \t\n\"'“‘([")
                is_br = bool(BRIDGE.match(first))
                is_pr = bool(PRONOUN.match(first))
                is_bp = bool(BARE_PRONOUN_VERB.match(first))
                is_hol = bool(HOLLOW.match(first)) or (len(unique) == 0)
                nw = len(words)
                c = _channels(sent)
                cost = sum(w in VOCAB["SUBORDINATE"] for w in words)
                depth = peak = 0
                for tok in re.findall(r"\w+|[(),;]", sent.lower()):
                    if tok == "(" or tok in VOCAB["SUBORDINATE"]:
                        depth += 1
                        peak = max(peak, depth)
                    elif tok in (")", ",", ";"):
                        depth = max(0, depth - 1)
                content = possible or words
                char_m = statistics.fmean(len(w) for w in content)
                syl_m = statistics.fmean(count_syllables(w) for w in content)
                decoding.append(
                    statistics.fmean([
                        min(1.0, c[4] / 2.0),
                        min(1.0, peak / 3.0),
                        min(1.0, cost * 6.0 / nw),
                        min(1.0, char_m / 10.0),
                        min(1.0, syl_m / 4.0),
                        min(1.0, nw / 45.0),
                    ])
                )
            sequence.append(sent)
            terms.append(unique)
            bridges.append(is_br)
            pronouns.append(is_pr)
            bare_pronouns.append(is_bp)
            hollow_flags.append(is_hol)
            lengths.append(nw)

        if start < len(sequence):
            slices.append((start, len(sequence)))
            last_s = sequence[-1]
            last_first = last_s.lstrip(" \t\n\"'“‘([（【")
            is_last_hollow = (
                (bool(ZH_HOLLOW.match(last_first)) if is_cjk_doc else False)
                or bool(HOLLOW.match(last_s.lstrip(" \t\n\"'“‘([")))
                or len(terms[-1]) == 0
            )
            if is_last_hollow:
                hollow_paragraphs.append({
                    "paragraph_index": para_idx,
                    "closing_sentence": last_s[:160],
                })

    n_sent = len(lengths)
    staccato = alternation = 0.0
    monotone_3runs = 0
    if n_sent > 1:
        learned = _learned_state_variation(sequence, is_cjk_doc=is_cjk_doc)
        staccato = sum(1 for i in range(1, n_sent) if lengths[i] <= 12 and lengths[i - 1] <= 12) / (n_sent - 1)
        axes = [(1 if L <= 16 else (-1 if 20 <= L <= 32 else 0)) for L in lengths]
        switches = sum(1 for i in range(1, n_sent) if axes[i] * axes[i - 1] == -1) / (n_sent - 1)
        contrast = statistics.fmean(
            abs(lengths[i] - lengths[i - 1]) / (lengths[i] + lengths[i - 1]) for i in range(1, n_sent)
        )
        alternation = (contrast + switches + learned) / 3.0
        for i in range(2, n_sent):
            if all(20 <= lengths[j] <= 32 for j in (i - 2, i - 1, i)):
                monotone_3runs += 1

    grounding: list[bool] = []
    terminal_incoming_ok: list[bool] = []
    for p_i, (a, b) in enumerate(slices, 1):
        if b - a < 2:
            continue
        reachable = set(terms[a])
        connected = False
        for item in terms[a + 1 : b]:
            connected = bool(reachable.intersection(item))
            if connected:
                reachable.update(item)
        grounding.append(connected)

        last_terms = set(terms[b - 1])
        has_incoming = bool(last_terms) and any(bool(set(terms[k]) & last_terms) for k in range(a, b - 1))
        last_str = sequence[b - 1]
        is_hollow_tail = (
            (bool(ZH_HOLLOW.match(last_str.lstrip(" \t\n\"'“‘([（【"))) if is_cjk_doc else False)
            or bool(HOLLOW.match(last_str.lstrip(" \t\n\"'“‘([")))
            or not last_terms
        )
        term_ok = has_incoming and (not is_hollow_tail)
        terminal_incoming_ok.append(term_ok)
        if not term_ok:
            ungrounded_paragraphs.append({
                "paragraph_index": p_i,
                "closing_sentence": sequence[b - 1][:160],
            })

    n_blocks = min(n_sent, 16)
    continuity = 0.0
    if n_blocks > 1:
        blocks = []
        for bi in range(n_blocks):
            lo = (bi * n_sent) // n_blocks
            hi = ((bi + 1) * n_sent) // n_blocks
            if hi > lo:
                blocks.append([
                    statistics.fmean(min(lengths[j] / 45.0, 1.0) for j in range(lo, hi)),
                    statistics.fmean(decoding[j] for j in range(lo, hi)),
                    statistics.fmean(1.0 if lengths[j] <= 16 else 0.0 for j in range(lo, hi)),
                ])
        if len(blocks) > 1:
            diffs = [
                sum(abs(blocks[i][k] - blocks[i - 1][k]) for k in range(3)) / 3.0
                for i in range(1, len(blocks))
            ]
            continuity = 1.0 - statistics.fmean(diffs)

    stable = {
        "sentences": n_sent,
        "paragraphs": len(slices),
        "micro_boundaries": max(0, n_sent - 1),
        "macro_boundaries": max(0, (n_sent - 1) // 6),
        "grounding_opportunities": len(grounding),
        "micro_staccato_burst": staccato,
        "micro_rhythm_alternation": alternation,
        "intra_sentence_decoding_load": statistics.fmean(decoding) if n_sent else 0.0,
        "macro_block_continuity": continuity,
        "dag_sink_grounding": statistics.fmean(1.0 if g else 0.0 for g in grounding) if grounding else 1.0,
    }

    def _measure_kernel(micro_decay: float, macro_decay: float, slots: int, rho: float = 1.65) -> tuple[dict, list[dict]]:
        missed = ambiguous = polluted = 0
        surprise: list[float] = []
        macro: dict[str, float] = {}
        episode: Counter = Counter()
        previous: list[tuple[str, ...]] = []
        ambig_examples: list[dict] = []
        for t, t_terms in enumerate(terms):
            if t > 0:
                scores: Counter = Counter()
                for age, items in enumerate(reversed(previous)):
                    for j, w in enumerate(items):
                        scores[w] += (micro_decay**age) * (2.0 if j == 0 else 1.0) / (1.0 + j / 12.0)
                hits = bool(set(t_terms).intersection(w for w, _ in scores.most_common(slots)))
                if not (hits or bridges[t]):
                    missed += 1
                is_ambig = pronouns[t] and (len(previous[-1]) >= 3 or not hits)
                if is_ambig:
                    ambiguous += 1
                    if bare_pronouns[t] and len(ambig_examples) < 10:
                        ambig_examples.append({
                            "sentence_index": t + 1,
                            "prev_candidate_count": len(previous[-1]),
                            "sentence_opening": sequence[t][:120],
                        })
            previous = (previous + [t_terms])[-2:]
            if t % 6 == 0:
                if t > 0:
                    remembered = [w for w in macro if w]
                    surprise.append(
                        1.0 - len(set(t_terms).intersection(remembered)) / max(1, min(4, len(t_terms)))
                    )
                episode = Counter({w: s for w, s in macro.items() if w})
            closing = (t % 6 == 5) or (t == len(terms) - 1)
            for w in list(episode):
                episode[w] *= macro_decay
            for w in t_terms:
                episode[w] += rho if closing else 1.0
            if closing:
                if hollow_flags[t]:
                    polluted += 1
                    episode[""] = max(episode.values(), default=0.0) + 1.0
                macro = dict(episode.most_common(4))

        f = dict(stable)
        denom = max(1, f["micro_boundaries"])
        f.update(
            unbridged_transition_rate=missed / denom,
            anaphoric_ambiguity_rate=ambiguous / denom,
            macro_retrieval_surprise=statistics.fmean(surprise) if surprise else 0.0,
            recency_slot_pollution=polluted / max(1, (f["sentences"] + 5) // 6),
        )
        domains = []
        if f["micro_boundaries"]:
            cadence_snr = (1.0 - f["micro_staccato_burst"] + f["micro_rhythm_alternation"]) / 2.0
            domains.extend([
                (2.0 - f["unbridged_transition_rate"] - f["anaphoric_ambiguity_rate"]) / 2.0,
                cadence_snr,
            ])
        if f["macro_boundaries"]:
            domains.append(
                (2.0 - f["macro_retrieval_surprise"] - f["recency_slot_pollution"] + f["macro_block_continuity"]) / 3.0
            )
        if f["grounding_opportunities"]:
            domains.append(f["dag_sink_grounding"])
        if f["sentences"]:
            domains.append(1.0 - f["intra_sentence_decoding_load"])
        f["wmbe_v1_clarity_score"] = statistics.fmean(domains) if domains else 0.0
        return f, ambig_examples

    evals = []
    head_preds = {}
    ambig_samples: list[dict] = []
    for target, out_key in HEADS.items():
        m_cfg = CALIBRATION[target]
        f_res, amb_ex = _measure_kernel(*m_cfg["memory"])
        if not ambig_samples:
            ambig_samples = amb_ex
        vals = [f_res[k] for k in FEATURES]
        pred = float(m_cfg["intercept"] + sum(v * wt for v, wt in zip(vals, m_cfg["weights"])))
        head_preds[out_key] = max(0.0, min(1.0, pred)) if target == "regressions" else max(0.0, pred)
        evals.append(f_res)

    averaged = {k: round(statistics.fmean(ev[k] for ev in evals), 5) for k in evals[0]}
    short_ratio = sum(1 for L in lengths if L <= 16) / max(1, n_sent)
    elab_ratio = sum(1 for L in lengths if 18 <= L <= 28) / max(1, n_sent)
    long_deriv_ratio = sum(1 for L in lengths if L >= 35) / max(1, n_sent)
    iqr_val = _quantile_iqr(lengths)

    averaged.update({
        k: round(v, 5) for k, v in head_preds.items()
    })
    averaged.update({
        "mean_sentence_words": round(statistics.fmean(lengths), 3) if lengths else 0.0,
        "sent_len_iqr": round(iqr_val, 3),
        "short_simple_le16_ratio": round(short_ratio, 4),
        "elaboration_18_28_ratio": round(elab_ratio, 4),
        "extended_derivation_ge35_ratio": round(long_deriv_ratio, 4),
        "monotone_20_32_3run_count": monotone_3runs,
        "terminal_entity_grounding_rate": round(
            statistics.fmean(1.0 if x else 0.0 for x in terminal_incoming_ok), 4
        ) if terminal_incoming_ok else 1.0,
        "hollow_ending_paragraph_count": len(hollow_paragraphs),
        "hollow_ending_paragraphs": hollow_paragraphs[:10],
        "ungrounded_paragraph_count": len(ungrounded_paragraphs),
        "ungrounded_paragraphs": ungrounded_paragraphs[:10],
        "bare_pronoun_ambiguity_examples": ambig_samples,
    })
    if is_cjk_doc:
        averaged["language_mode"] = "zh_or_bilingual"
    return averaged


def _std_num(val: str) -> str:
    return re.sub(r"\s+", "", val.lower()).replace("−", "-").replace("μ", "µ").replace("℃", "°c")


def _extract_entities(sent: str, is_cjk_doc: bool = False) -> set[str]:
    if is_cjk_doc:
        return set(extract_cjk_terms(sent))
    return {
        w for w in WORD.findall(sent.lower())
        if len(w) >= 3 and any(c.isalpha() for c in w) and w not in EXCLUDED
    }


def _extract_measurements(text: str, is_cjk_doc: bool = False) -> set[str]:
    pat = QUANTITY_BILINGUAL if is_cjk_doc else QUANTITY
    return {_std_num(v) for v in pat.findall(text)}


def _extract_bindings(text: str, is_cjk_doc: bool = False) -> set[str]:
    out = {_std_num(f"{n} {u}{s}") for n, u, s in UNIT_BINDING.findall(text)}
    if is_cjk_doc:
        out |= {_std_num(f"{n}{u}") for n, u in UNIT_BINDING_ZH.findall(text)}
    for op, num in STAT_SIGN.findall(text):
        norm_op = op.replace("≤", "<=").replace("≥", ">=").replace(r"\le", "<=").replace(r"\ge", ">=")
        try:
            out.add(f"p{norm_op}{float(num)}")
        except ValueError:
            out.add(f"p{norm_op}{num}")
    return out


def _extract_citations(text: str, is_cjk_doc: bool = False) -> set[str]:
    found = set(CITE.findall(text)) | set(AUTHOR_CITE.findall(text))
    if is_cjk_doc:
        found |= {c.replace("（", "(").replace("）", ")").replace("，", ",").replace("；", ";") for c in ZH_AUTHOR_CITE.findall(text)}
    return {re.sub(r"\s+", " ", c.strip()) for c in found}


def check_gate0_conservation(source_text: str, revised_text: str) -> dict:
    """Verify 100% quantity, unit-binding, entity-context, and citation conservation."""
    is_cjk_doc = is_substantial_cjk(source_text) or is_substantial_cjk(revised_text)
    splitter = split_sentences_bilingual if is_cjk_doc else split_sentences
    src_sents = list(splitter(source_text))
    rev_sents = list(splitter(revised_text))
    rev_indexed = [(_extract_measurements(s, is_cjk_doc), _extract_entities(s, is_cjk_doc)) for s in rev_sents]

    src_quants = sorted(_extract_measurements(source_text, is_cjk_doc))
    missing_quantities = []
    context_swapped_quantities = []
    for q in src_quants:
        src_contexts = [sorted(_extract_entities(s, is_cjk_doc)) for s in src_sents if q in _extract_measurements(s, is_cjk_doc)]
        present_anywhere = any(q in rq for rq, _ in rev_indexed)
        if not present_anywhere:
            missing_quantities.append(q)
        elif not any(
            q in rq and any((not keys) or bool(set(keys) & rterms) for keys in src_contexts)
            for rq, rterms in rev_indexed
        ):
            context_swapped_quantities.append(q)

    missing_bindings = sorted(_extract_bindings(source_text, is_cjk_doc) - _extract_bindings(revised_text, is_cjk_doc))
    missing_citations = sorted(_extract_citations(source_text, is_cjk_doc) - _extract_citations(revised_text, is_cjk_doc))
    novel_quantities = sorted(_extract_measurements(revised_text, is_cjk_doc) - set(src_quants))

    passed = not (
        missing_quantities
        or context_swapped_quantities
        or missing_bindings
        or missing_citations
        or novel_quantities
    )
    return {
        "gate0_conserved": passed,
        "source_sha256": hashlib.sha256(source_text.encode("utf-8")).hexdigest(),
        "revised_sha256": hashlib.sha256(revised_text.encode("utf-8")).hexdigest(),
        "n_source_quantities": len(src_quants),
        "missing_quantities": missing_quantities,
        "entity_context_swapped_quantities": context_swapped_quantities,
        "missing_unit_or_pvalue_bindings": missing_bindings,
        "missing_citations": missing_citations,
        "hallucinated_new_quantities": novel_quantities,
    }


def write_output(payload: dict, output_path: str) -> None:
    p = Path(output_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Success! Data written to: {p}")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="DualScaleWMBE v1 Bilingual Cognitive Prose Scorer & Gate-0 Fact Conservation Verifier (v2.3)"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_score = sub.add_parser("score", help="Score manuscript prose with DualScaleWMBE v1")
    p_score.add_argument("--input", required=True, help="Path to .md, .tex, .docx, .txt, or .pdf")
    p_score.add_argument("--output", required=True, help="Output JSON path")

    p_cons = sub.add_parser("conserve", help="Gate-0 fact/unit/citation conservation check")
    p_cons.add_argument("--source", required=True, help="Original draft file before polishing")
    p_cons.add_argument("--revised", required=True, help="Polished draft file after editing")
    p_cons.add_argument("--output", required=True, help="Output JSON path")

    p_ver = sub.add_parser("verify-revision", help="Run full 4-gate SciEdit-RLVR + surface De-AI check")
    p_ver.add_argument("--source", required=True, help="Original draft file before polishing")
    p_ver.add_argument("--revised", required=True, help="Polished draft file after editing")
    p_ver.add_argument("--min-iqr", type=float, default=4.0)
    p_ver.add_argument("--max-staccato", type=float, default=0.35)
    p_ver.add_argument("--min-terminal-grounding", type=float, default=0.80)
    p_ver.add_argument("--output", required=True, help="Output JSON path")

    args = parser.parse_args(argv)

    if args.command == "score":
        _, clean = read_manuscript_prose(Path(args.input))
        metrics = evaluate_prose_text(clean)
        metrics["file"] = str(Path(args.input))
        write_output(metrics, args.output)

    elif args.command == "conserve":
        src_raw, _ = read_manuscript_prose(Path(args.source))
        rev_raw, _ = read_manuscript_prose(Path(args.revised))
        res = check_gate0_conservation(src_raw, rev_raw)
        write_output(res, args.output)
        if not res["gate0_conserved"]:
            print("ERROR: Gate-0 fact/unit/citation conservation FAILED.", file=sys.stderr)
            sys.exit(1)

    elif args.command == "verify-revision":
        sys.path.insert(0, str(HERE))
        import audit_scaffolding_and_cadence as surface  # noqa: E402

        src_raw, src_clean = read_manuscript_prose(Path(args.source))
        rev_raw, rev_clean = read_manuscript_prose(Path(args.revised))
        g0 = check_gate0_conservation(src_raw, rev_raw)
        m_src = evaluate_prose_text(src_clean)
        m_rev = evaluate_prose_text(rev_clean)
        surf = surface.audit_tex(Path(args.revised), include_wmbe=False)

        clarity_gain = round(m_rev["wmbe_v1_clarity_score"] - m_src["wmbe_v1_clarity_score"], 5)
        gates = {
            "gate0_fact_conservation": g0["gate0_conserved"],
            "surface_deai_and_scaffolding": surf["verdict"] == "PASS",
            "cadence_anti_chopper": (
                m_rev["sent_len_iqr"] >= args.min_iqr
                and m_rev["micro_staccato_burst"] <= args.max_staccato
            ),
            "terminal_dag_closure": (
                m_rev["terminal_entity_grounding_rate"] >= args.min_terminal_grounding
                and m_rev["hollow_ending_paragraph_count"] == 0
            ),
            "working_memory_non_degradation": (
                clarity_gain >= -0.02 or m_rev["wmbe_v1_clarity_score"] >= 0.65
            ),
        }
        verdict = "PASS" if all(gates.values()) else "FAIL"
        out = {
            "verdict": verdict,
            "gates": gates,
            "wmbe_v1_clarity_gain": clarity_gain,
            "source_wmbe": m_src,
            "revised_wmbe": m_rev,
            "gate0_details": g0,
            "surface_audit": surf,
        }
        write_output(out, args.output)
        if verdict != "PASS":
            failed = [k for k, v in gates.items() if not v]
            print(f"ERROR: Revision failed gates: {failed}", file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    main()
