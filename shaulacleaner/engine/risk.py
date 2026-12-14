"""Risk label of each cleaner category id (all OSes): "safe", "review" or "permanent"."""
from ..i18n import tr

_SAFE = ("thumbs", "user_temp", "win_temp", "do_cache", "dumps", "chrome", "edge", "brave", "opera", "firefox",
         "chromium", "discord", "spotify", "steam_web", "user_caches", "tmp", "flatpak_caches", "logs", "crash")
RISK = {**dict.fromkeys(_SAFE, "safe"), "nvidia": "review", "wu_cache": "review", "xcode": "review",
        "recycle": "permanent", "trash": "permanent"}
WHY = {"safe": "Rebuilt automatically; nothing you need is lost.",
       "review": "Rebuilt later, but the next start or load can be slower. Have a look first.",
       "permanent": "Deleted for good. It can't be undone."}


def risk_of(cat_id):
    """(risk, why). An unknown id, or a value outside the three, is "review": the cautious answer."""
    r = RISK.get(cat_id)
    r = r if r in WHY else "review"
    return r, tr(WHY[r])
