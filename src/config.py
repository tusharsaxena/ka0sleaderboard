#!/usr/bin/env python
# -*- coding: utf-8 -*-

# -----------------------------------------------------------------------------
# Title       : config.py
# Author      : aDd1kTeD2Ka0s (add1kted2ka0s@gmail.com)
# Date        : 20-Jun-2014
# Description : Ka0s Leaderboard - Configuration
# -----------------------------------------------------------------------------

# -------------------------------------
# Imports
# -------------------------------------

from .gui.colors import RGB

# -------------------------------------
# application.py
# -------------------------------------

NAME = "Ka0s Leaderboard"
WINDOW_OPACITY = 0.7
FONT_SIZE = 12
X = FONT_SIZE / 1.8  # approx letter width
ROW_HEIGHT = 16
# pos, name, car, laps, completion, sign lead, diff lead, sign prev, diff prev, sign you, diff you, splits, current lap, last lap, best lap, misc
COL_WIDTHS = (X * 2, X * 18, X * 15, X * 8, X * 8, X * 1, X * 8, X * 1, X * 8, X * 1, X * 9, X * 21, X * 9, X * 9, X * 9, X * 30)
BORDER = 5
TOP_OFFSET = 0
PIN_WIDTH = 10
WIDTH = sum(COL_WIDTHS) + BORDER + PIN_WIDTH

# Delta coloring modes:
#MODE_NO_ROC_DELTA = 0  # don use delta rate of change (delta of delta)
#MODE_ROC_DELTA_FULL = 1  # color according to roc (smoothly from red to green, like in Rivali Delta) - default
#MODE_ROC_DELTA_ONLY_DIRECTION = 2  # use only roc sign (improving - green, else - red)

#COLORING_MODE = MODE_NO_ROC_DELTA
#ROC_FACTOR = 10  # how fast color changes, bigger - faster

#COLOR_LEAD = RGB(0, 255, 0)
#COLOR_LOOSE = RGB(250, 60, 60)
COLOR_TEXT = RGB(255, 255, 255)
COLOR_SELF = RGB(245, 245, 103)
COLOR_TOGGLEABLE = RGB(85, 171, 140)
INCLUDE_LEADER = True

DELTA_MODE_TEXTS = ["R", "H"]
DELTA_MODE_VALUES = [False, True]

N_COLUMNS_VALUES = range(5, len(COL_WIDTHS) + 1)[::-1]
N_COLUMNS_TEXTS = ["<<"] * len(COL_WIDTHS)

NUMBER_ROWS_VARIANTS = range(2, 11)

DEFAULT_SETTINGS = {"number_of_positions": 5, "number_of_columns": 12, "lap_time_mode": "best_lap"}

HEADER_ROWS = 2

COL_POSITION = 0
COL_NAME = 1
COL_CAR = 2
COL_LAPS = 3
COL_COMPLETION = 4
COL_SIGN_LEAD = 5
COL_DIFF_LEAD = 6
COL_SIGN_PREV = 7
COL_DIFF_PREV = 8
COL_SIGN_YOU = 9
COL_DIFF_YOU = 10
COL_SPLITS = 11
COL_CURR_LAP = 12
COL_LAST_LAP = 13
COL_BEST_LAP = 14
COL_MISC = 15

N_LABELS = HEADER_ROWS + max(NUMBER_ROWS_VARIANTS)
GRID_TOP_OFFSET = TOP_OFFSET + BORDER * 2
MAX_HEIGHT = GRID_TOP_OFFSET + ROW_HEIGHT * N_LABELS

# -------------------------------------
# race_status.py
# -------------------------------------

PREVIOUS_LAP_SPLITS_DECAY = False
PREVIOUS_LAP_SPLITS_DECAY_TIME = 10000
