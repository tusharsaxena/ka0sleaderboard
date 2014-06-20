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
WINDOW_OPACITY = 0.5
FONT_SIZE = 12
X = FONT_SIZE / 1.8  # approx letter width
ROW_HEIGHT = 16
# pos, name, car, laps, completion, +lead, +prev, +you, splits, current lap, last lap, best lap
COL_WIDTHS = (X * 2, X * 18, X * 15, X * 6, X * 12, X * 7, X * 7, X * 7, X * 30, X * 9, X * 9, X * 9)
BORDER = 5
TOP_OFFSET = 0
PIN_WIDTH = 10
WIDTH = sum(COL_WIDTHS) + BORDER + PIN_WIDTH

# Delta coloring modes:
MODE_NO_ROC_DELTA = 1  # don use delta rate of change (delta of delta)
MODE_ROC_DELTA_FULL = 1  # color according to roc (smoothly from red to green, like in Rivali Delta) - default
MODE_ROC_DELTA_ONLY_DIRECTION = 2  # use only roc sign (improving - green, else - red)

COLORING_MODE = MODE_ROC_DELTA_FULL
ROC_FACTOR = 10  # how fast color chages, bigger - faster

COLOR_LEAD = RGB(0, 255, 0)
COLOR_LOOSE = RGB(250, 60, 60)
COLOR_TEXT = RGB(255, 255, 255)
COLOR_SELF = RGB(245, 245, 103)
COLOR_TOGGLEABLE = RGB(85, 171, 140)
INCLUDE_LEADER = True

DELTA_MODE_TEXTS = ["R", "H"]
DELTA_MODE_VALUES = [False, True]

N_COLUMNS_VALUES = range(5,len(COL_WIDTHS)+1)[::-1]
N_COLUMNS_TEXTS = ["<<"] * len(COL_WIDTHS)

NUMBER_ROWS_VARIANTS = range(2,11)

DEFAULT_SETTINGS = {"number_of_positions": 5, "number_of_columns": 12, "lap_time_mode": "best_lap"}

HEADER_ROWS = 2

COL_POSITION = 0
COL_NAME = 1
COL_CAR = 2
COL_LAPS = 3
COL_COMPLETION = 4
COL_DIFF_LEAD = 5
COL_DIFF_PREV = 6
COL_DIFF_YOU = 7
COL_SPLITS = 8
COL_CURR_LAP = 9
COL_LAST_LAP = 10
COL_BEST_LAP = 11

# -------------------------------------
# race_status.py
# -------------------------------------

PREVIOUS_LAP_SPLITS_DECAY = False
PREVIOUS_LAP_SPLITS_DECAY_TIME = 10000
