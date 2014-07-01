# !/usr/bin/env python
# -*- coding: utf-8 -*-

# -----------------------------------------------------------------------------
# Title       : application.py
# Author      : aDd1kTeD2Ka0s (add1kted2ka0s@gmail.com)
# Date        : 20-Jun-2014
# Description : Ka0s Leaderboard - Main AC application
#             : Original code by Rombik
# -----------------------------------------------------------------------------

# -------------------------------------
# Imports
# -------------------------------------

# Add User home directory to path
import sys

sys.path.insert(0, 'apps/python/ka0sleaderboard/klb/dll')

# Import log_trackback
from klb.src.utils import log_traceback

try:
	from klb.src.application import app
except:
	log_traceback()
	raise

#-------------------------------------
def acMain(ac_version):
	#-------------------------------------
	try:
		return app.on_startup(ac_version)
	except Exception:
		log_traceback()
		raise

# -------------------------------------
def acUpdate(dt):
	# -------------------------------------
	try:
		app.on_update(dt)
	except Exception:
		log_traceback()
