"""مولّد تلقائياً — مكتبة traj_dist2 لـ APL.

مكتبة traj_dist للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية traj_dist، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRAJ_DIST2_FUNCS = {
    "تراج_ديست_بيديست_باسيك_سفيريكال_الونج_تراك_ديستانك": "traj_dist.pydist.basic_spherical.along_track_distance",
    "تراج_ديست_بيديست_باسيك_سفيريكال_بوينت_إلى_مسار": "traj_dist.pydist.basic_spherical.point_to_path",
    "تراج_ديست_بيديست_باسيك_سفيريكال_جريت_سيركل_ديستانك": "traj_dist.pydist.basic_spherical.great_circle_distance",
    "تراج_ديست_بيديست_باسيك_سفيريكال_جريت_سيركل_ديستانك_تراج": "traj_dist.pydist.basic_spherical.great_circle_distance_traj",
    "تراج_ديست_بيديست_باسيك_سفيريكال_سفيريكال_2_كارت": "traj_dist.pydist.basic_spherical.spherical2Cart",
    "تراج_ديست_بيديست_باسيك_سفيريكال_كارت_2_سفيريكال": "traj_dist.pydist.basic_spherical.cart2Spherical",
    "تراج_ديست_بيديست_باسيك_سفيريكال_كروس_تراك_بوينت": "traj_dist.pydist.basic_spherical.cross_track_point",
    "تراج_ديست_بيديست_باسيك_سفيريكال_كروس_تراك_ديستانك": "traj_dist.pydist.basic_spherical.cross_track_distance",
    "تراج_ديست_بيديست_باسيك_سفيريكال_ينيتيال_بيرينج": "traj_dist.pydist.basic_spherical.initial_bearing",
    "تراج_ديست_بيديست_باسيك_يوكليدين_بوينت_إلى_تراجيكتوري": "traj_dist.pydist.basic_euclidean.point_to_trajectory",
    "تراج_ديست_بيديست_باسيك_يوكليدين_بوينت_إلى_سيج": "traj_dist.pydist.basic_euclidean.point_to_seg",
    "تراج_ديست_بيديست_باسيك_يوكليدين_سيركل_سطر_تقاطع": "traj_dist.pydist.basic_euclidean.circle_line_intersection",
    "تراج_ديست_بيديست_باسيك_يوكليدين_يوكل_ديست": "traj_dist.pydist.basic_euclidean.eucl_dist",
    "تراج_ديست_بيديست_باسيك_يوكليدين_يوكل_ديست_تراج": "traj_dist.pydist.basic_euclidean.eucl_dist_traj",
    "تراج_ديست_بيديست_دتو_س_دتو": "traj_dist.pydist.dtw.s_dtw",
    "تراج_ديست_بيديست_دتو_ي_دتو": "traj_dist.pydist.dtw.e_dtw",
    "تراج_ديست_بيديست_ديسكريت_فريتشيت_ديسكريت_فريتشيت": "traj_dist.pydist.discret_frechet.discret_frechet",
    "تراج_ديست_بيديست_سبد_س_سبد": "traj_dist.pydist.sspd.s_spd",
    "تراج_ديست_بيديست_سبد_س_سبد_2": "traj_dist.pydist.sspd.s_sspd",
    "تراج_ديست_بيديست_سبد_ي_سبد": "traj_dist.pydist.sspd.e_spd",
    "تراج_ديست_بيديست_سبد_ي_سبد_2": "traj_dist.pydist.sspd.e_sspd",
    "تراج_ديست_بيديست_سود_جد_أول_أدنى_بوينتس": "traj_dist.pydist.sowd.find_first_min_points",
    "تراج_ديست_بيديست_سود_سود": "traj_dist.pydist.sowd.sowd",
    "تراج_ديست_بيديست_سود_سود_بروت": "traj_dist.pydist.sowd.sowd_brut",
    "تراج_ديست_بيديست_سود_سود_جريد": "traj_dist.pydist.sowd.sowd_grid",
    "تراج_ديست_بيديست_سود_سود_جريد_بروت": "traj_dist.pydist.sowd.sowd_grid_brut",
    "تراج_ديست_بيديست_سود_ود_جريد": "traj_dist.pydist.sowd.owd_grid",
    "تراج_ديست_بيديست_سود_ود_جريد_بروت": "traj_dist.pydist.sowd.owd_grid_brut",
    "تراج_ديست_بيديست_سيجمينت_ديستانك_سيجمينتس_ديستانك": "traj_dist.pydist.segment_distance.segments_distance",
    "تراج_ديست_بيديست_سيجمينت_ديستانك_ميكسيد_ديستانك": "traj_dist.pydist.segment_distance.mixed_distance",
    "تراج_ديست_بيديست_سيجمينت_ديستانك_ورديريد_ميكسيد_ديستانك": "traj_dist.pydist.segment_distance.ordered_mixed_distance",
    "تراج_ديست_بيديست_فريتشيت_LF_BF": "traj_dist.pydist.frechet.LF_BF",
    "تراج_ديست_بيديست_فريتشيت_LR_BR": "traj_dist.pydist.frechet.LR_BR",
    "تراج_ديست_بيديست_فريتشيت_ديسيسيون_بروبليم": "traj_dist.pydist.frechet.decision_problem",
    "تراج_ديست_بيديست_فريتشيت_فري_سطر": "traj_dist.pydist.frechet.free_line",
    "تراج_ديست_بيديست_فريتشيت_فريتشيت": "traj_dist.pydist.frechet.frechet",
    "تراج_ديست_بيديست_فريتشيت_كومبوت_كريتيكال_قيم": "traj_dist.pydist.frechet.compute_critical_values",
    "تراج_ديست_بيديست_لكس_س_لكس": "traj_dist.pydist.lcss.s_lcss",
    "تراج_ديست_بيديست_لكس_ي_لكس": "traj_dist.pydist.lcss.e_lcss",
    "تراج_ديست_بيديست_لينيسيل_تراجيكتوري_جريد": "traj_dist.pydist.linecell.trajectory_grid",
    "تراج_ديست_بيديست_لينيسيل_تراجيكتوري_ضبط_جريد": "traj_dist.pydist.linecell.trajectory_set_grid",
    "تراج_ديست_بيديست_لينيسيل_جلب_يكستريموم": "traj_dist.pydist.linecell.get_extremum",
    "تراج_ديست_بيديست_لينيسيل_لينيسيل_لاتس_بيجير_ستيب": "traj_dist.pydist.linecell.linecell_lats_bigger_step",
    "تراج_ديست_بيديست_لينيسيل_لينيسيل_لونس_بيجير_ستيب": "traj_dist.pydist.linecell.linecell_lons_bigger_step",
    "تراج_ديست_بيديست_هاوسدورف_س_ديريكتيد_هاوسدورف": "traj_dist.pydist.hausdorff.s_directed_hausdorff",
    "تراج_ديست_بيديست_هاوسدورف_س_هاوسدورف": "traj_dist.pydist.hausdorff.s_hausdorff",
    "تراج_ديست_بيديست_هاوسدورف_ي_ديريكتيد_هاوسدورف": "traj_dist.pydist.hausdorff.e_directed_hausdorff",
    "تراج_ديست_بيديست_هاوسدورف_ي_هاوسدورف": "traj_dist.pydist.hausdorff.e_hausdorff",
    "تراج_ديست_بيديست_يدر_س_يدر": "traj_dist.pydist.edr.s_edr",
    "تراج_ديست_بيديست_يدر_ي_يدر": "traj_dist.pydist.edr.e_edr",
    "تراج_ديست_بيديست_يرب_س_يرب": "traj_dist.pydist.erp.s_erp",
    "تراج_ديست_بيديست_يرب_ي_يرب": "traj_dist.pydist.erp.e_erp",
    "تراج_ديست_ديستانك_بديست": "traj_dist.distance.pdist",
    "تراج_ديست_ديستانك_دتو": "traj_dist.distance.dtw",
    "تراج_ديست_ديستانك_ديسكريت_فريتشيت": "traj_dist.distance.discret_frechet",
    "تراج_ديست_ديستانك_سبد": "traj_dist.distance.sspd",
    "تراج_ديست_ديستانك_سود_جريد": "traj_dist.distance.sowd_grid",
    "تراج_ديست_ديستانك_فريتشيت": "traj_dist.distance.frechet",
    "تراج_ديست_ديستانك_كديست": "traj_dist.distance.cdist",
    "تراج_ديست_ديستانك_لكس": "traj_dist.distance.lcss",
    "تراج_ديست_ديستانك_هاوسدورف": "traj_dist.distance.hausdorff",
    "تراج_ديست_ديستانك_يدر": "traj_dist.distance.edr",
    "تراج_ديست_ديستانك_يرب": "traj_dist.distance.erp",
}

TRAJ_DIST2_CONSTS = {
    "تراج_ديست_بيديست_باسيك_سفيريكال_R": "traj_dist.pydist.basic_spherical.R",
    "تراج_ديست_بيديست_سيجمينت_ديستانك_HPI": "traj_dist.pydist.segment_distance.HPI",
    "تراج_ديست_بيديست_سيجمينت_ديستانك_PI": "traj_dist.pydist.segment_distance.PI",
}

IMPORT_MODULES = ['traj_dist', 'traj_dist.distance', 'traj_dist.pydist.basic_euclidean', 'traj_dist.pydist.basic_spherical', 'traj_dist.pydist.discret_frechet', 'traj_dist.pydist.dtw', 'traj_dist.pydist.edr', 'traj_dist.pydist.erp', 'traj_dist.pydist.frechet', 'traj_dist.pydist.hausdorff', 'traj_dist.pydist.lcss', 'traj_dist.pydist.linecell', 'traj_dist.pydist.segment_distance', 'traj_dist.pydist.sowd', 'traj_dist.pydist.sspd']
IMPORT_CHECK = r"(?<![\w.])(?:traj_dist)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRAJ_DIST2_HELP = [
    "# traj_dist2 - مكتبة traj_dist للغة APL",
]

_TRAJ_DIST2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _traj_dist2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRAJ_DIST2_CONSTS:
        return TRAJ_DIST2_CONSTS[word]
    if word in TRAJ_DIST2_FUNCS:
        return TRAJ_DIST2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRAJ_DIST2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRAJ_DIST2_TOKEN.sub(_traj_dist2_replace, text)
