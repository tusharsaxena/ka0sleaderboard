import sys
sys.path.insert(0, 'apps/python/ka0sleaderboard/DLLs')

from src.utils import log_traceback
try:
    from src.application import app
except:
    log_traceback()
    raise


def acMain(ac_version):
    try:
        return app.on_startup(ac_version)
    except Exception:
        log_traceback()
        raise


def acUpdate(dt):
    try:
        app.on_update(dt)
    except Exception:
        log_traceback()
