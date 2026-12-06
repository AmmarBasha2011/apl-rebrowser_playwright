"""مولّد تلقائياً — مكتبة rebrowser_playwright لـ APL.

مكتبة rebrowser_playwright للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rebrowser_playwright، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REBROWSER_PLAYWRIGHT_FUNCS = {
    "ريبروسير_بليوريغت_اسينك_ابي_اسينك_بليوريغت": "rebrowser_playwright.async_api.async_playwright",
    "ريبروسير_بليوريغت_اسينك_ابي_يكسبيكت": "rebrowser_playwright.async_api.Expect",
    "ريبروسير_بليوريغت_اسينك_ابي_يكسبيكت_سوفت": "rebrowser_playwright.async_api.Expect.soft",
    "ريبروسير_بليوريغت_اسينك_ابي_يكسبيكت_ضبط_خيارات": "rebrowser_playwright.async_api.Expect.set_options",
    "ريبروسير_بليوريغت_تزامن_ابي_تزامن_بليوريغت": "rebrowser_playwright.sync_api.sync_playwright",
    "ريبروسير_بليوريغت_تزامن_ابي_يكسبيكت": "rebrowser_playwright.sync_api.Expect",
    "ريبروسير_بليوريغت_تزامن_ابي_يكسبيكت_سوفت": "rebrowser_playwright.sync_api.Expect.soft",
    "ريبروسير_بليوريغت_تزامن_ابي_يكسبيكت_ضبط_خيارات": "rebrowser_playwright.sync_api.Expect.set_options",
}

REBROWSER_PLAYWRIGHT_CONSTS = {
}

IMPORT_MODULES = ['rebrowser_playwright', 'rebrowser_playwright.async_api', 'rebrowser_playwright.sync_api']
IMPORT_CHECK = r"(?<![\w.])(?:rebrowser_playwright)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REBROWSER_PLAYWRIGHT_HELP = [
    "# rebrowser_playwright - مكتبة rebrowser_playwright للغة APL",
]

_REBROWSER_PLAYWRIGHT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rebrowser_playwright_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REBROWSER_PLAYWRIGHT_CONSTS:
        return REBROWSER_PLAYWRIGHT_CONSTS[word]
    if word in REBROWSER_PLAYWRIGHT_FUNCS:
        return REBROWSER_PLAYWRIGHT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REBROWSER_PLAYWRIGHT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REBROWSER_PLAYWRIGHT_TOKEN.sub(_rebrowser_playwright_replace, text)
