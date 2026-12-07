"""مولّد تلقائياً — مكتبة arcgis2geojson لـ APL.

مكتبة arcgis2geojson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arcgis2geojson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARCGIS2GEOJSON_FUNCS = {
    "اركجيس_2_جيوجسون_أغلق_رينج": "arcgis2geojson.closeRing",
    "اركجيس_2_جيوجسون_اركجيس_2_جيوجسون": "arcgis2geojson.arcgis2geojson",
    "اركجيس_2_جيوجسون_اري_ينتيرسيكتس_اري": "arcgis2geojson.arrayIntersectsArray",
    "اركجيس_2_جيوجسون_بوينتس_يكوال": "arcgis2geojson.pointsEqual",
    "اركجيس_2_جيوجسون_جلب_يد": "arcgis2geojson.getId",
    "اركجيس_2_جيوجسون_رينج_هل_كلوكويس": "arcgis2geojson.ringIsClockwise",
    "اركجيس_2_جيوجسون_فيرتيكس_ينتيرسيكتس_فيرتيكس": "arcgis2geojson.vertexIntersectsVertex",
    "اركجيس_2_جيوجسون_كورديناتيس_يحتوي_بوينت": "arcgis2geojson.coordinatesContainPoint",
    "اركجيس_2_جيوجسون_كورديناتيس_يحتوي_كورديناتيس": "arcgis2geojson.coordinatesContainCoordinates",
    "اركجيس_2_جيوجسون_كونفيرت": "arcgis2geojson.convert",
    "اركجيس_2_جيوجسون_كونفيرت_رينجس_إلى_جيو_JSON": "arcgis2geojson.convertRingsToGeoJSON",
    "اركجيس_2_جيوجسون_مين": "arcgis2geojson.main",
}

ARCGIS2GEOJSON_CONSTS = {
}

IMPORT_MODULES = ['arcgis2geojson']
IMPORT_CHECK = r"(?<![\w.])(?:arcgis2geojson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARCGIS2GEOJSON_HELP = [
    "# arcgis2geojson - مكتبة arcgis2geojson للغة APL",
]

_ARCGIS2GEOJSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arcgis2geojson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARCGIS2GEOJSON_CONSTS:
        return ARCGIS2GEOJSON_CONSTS[word]
    if word in ARCGIS2GEOJSON_FUNCS:
        return ARCGIS2GEOJSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARCGIS2GEOJSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARCGIS2GEOJSON_TOKEN.sub(_arcgis2geojson_replace, text)
