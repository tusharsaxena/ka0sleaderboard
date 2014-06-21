# !/usr/bin/env python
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

import ac
from .gui.colors import RGB
from .sim_info import info
from .utils import log

# -------------------------------------
# application.py
# -------------------------------------

NAME = "Ka0s Leaderboard"
WINDOW_OPACITY = 0.7
FONT_SIZE = 12
X = FONT_SIZE / 1.8  # approx letter width
ROW_HEIGHT = 16
# pos, name, car, laps, completion, diff lead, diff prev, diff you, splits, current lap, last lap, best lap, misc
COL_WIDTHS = (X * 2, X * 18, X * 15, X * 8, X * 8, X * 9, X * 9, X * 9, X * 21, X * 9, X * 9, X * 9, X * 30)
COL_LABELS = ("#", "Name", "Car", "Laps", "Compl", "+Lead", "+Prev", "+You", "Splits", "Curr", "Last", "Best", "Misc")
BORDER = 5
TOP_OFFSET = 0
PIN_WIDTH = 10
WIDTH = sum(COL_WIDTHS) + BORDER + PIN_WIDTH

# COLORS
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
COL_DIFF_LEAD = 5
COL_DIFF_PREV = 6
COL_DIFF_YOU = 7
COL_SPLITS = 8
COL_CURR_LAP = 9
COL_LAST_LAP = 10
COL_BEST_LAP = 11
COL_MISC = 12

N_LABELS = HEADER_ROWS + max(NUMBER_ROWS_VARIANTS)
GRID_TOP_OFFSET = TOP_OFFSET + BORDER * 2
MAX_HEIGHT = GRID_TOP_OFFSET + ROW_HEIGHT * N_LABELS

"""
COLUMN_SETTINGS = [
	{
	'id': 'COL_POSITION',
	'label': '#',
	'width': 2
	},
	{
	'id': 'COL_NAME',
	'label': 'Name',
	'width': 18
	},
	{
	'id': 'COL_CAR',
	'label': 'Car',
	'width': 15
	},
	{
	'id': 'COL_LAPS',
	'label': 'Laps',
	'width': 8
	},
	{
	'id': 'COL_COMPLETION',
	'label': 'Compl',
	'width': 8
	},
	{
	'id': 'COL_DIFF_LEAD',
	'label': 'Lead',
	'width': 8
	},
	{
	'id': 'COL_DIFF_PREV',
	'label': 'Prev',
	'width': 8
	},
	{
	'id': 'COL_DIFF_YOU',
	'label': 'You',
	'width': 8
	},
	{
	'id': 'COL_SPLIT',
	'label': 'S',
	'width': 21
	},
	{
	'id': 'COL_CURR_LAP',
	'label': 'Curr',
	'width': 9
	},
	{
	'id': 'COL_LAST_LAP',
	'label': 'Last',
	'width': 9
	},
	{
	'id': 'COL_BEST_LAP',
	'label': 'Best',
	'width': 9
	},
	{
	'id': 'COL_MISC',
	'label': 'Misc',
	'width': 30
	}
]

NEW_SUM_COL_WIDTHS = 0
NEW_COL_LABELS = tuple()
NEW_COL_POSITIONS = dict()
SPLIT_COUNT = len(ac.getCurrentSplits(0))
column_counter = 0
for entry in COLUMN_SETTINGS:
	if entry['id'] == 'COL_SPLIT':
		for i in range(SPLIT_COUNT):
			NEW_SUM_COL_WIDTHS += (X * entry['width'])
			NEW_COL_LABELS += (entry['label'] + str(i + 1),)
			NEW_COL_POSITIONS[entry['id'] + '_' + str(i + 1)] = column_counter
			column_counter += 1
	else:
		NEW_SUM_COL_WIDTHS += (X * entry['width'])
		NEW_COL_LABELS += (entry['label'],)
		NEW_COL_POSITIONS[entry['id']] = column_counter
		column_counter += 1

NEW_WIDTH = NEW_SUM_COL_WIDTHS + BORDER + PIN_WIDTH

NEW_N_COLUMNS_VALUES = range(5, len(NEW_COL_LABELS) + 1)[::-1]
NEW_N_COLUMNS_TEXTS = ["<<"] * len(NEW_COL_LABELS)

NEW_NUMBER_ROWS_VARIANTS = range(2, 11)
NEW_N_LABELS = HEADER_ROWS + max(NEW_NUMBER_ROWS_VARIANTS)

log('WIDTH     : %d' % (WIDTH))
log('NEW_WIDTH : %d' % (NEW_WIDTH))
log('COL_LABELS     : %s' % (str(COL_LABELS)))
log('NEW_COL_LABELS : %s' % (str(NEW_COL_LABELS)))
log('N_COLUMNS_VALUES     : %s' % (str(N_COLUMNS_VALUES)))
log('NEW_N_COLUMNS_VALUES : %s' % (str(NEW_N_COLUMNS_VALUES)))
log('NUMBER_ROWS_VARIANTS     : %s' % (str(NUMBER_ROWS_VARIANTS)))
log('NEW_NUMBER_ROWS_VARIANTS : %s' % (str(NEW_NUMBER_ROWS_VARIANTS)))
log('N_LABELS     : %s' % (str(N_LABELS)))
log('NEW_N_LABELS : %s' % (str(NEW_N_LABELS)))
log('NEW_COL_POSITIONS : %s' % (str(NEW_COL_POSITIONS)))
log('SPLIT_COUNT : %d' % (SPLIT_COUNT))
"""

# -------------------------------------
# race_status.py
# -------------------------------------

PREVIOUS_LAP_SPLITS_DECAY = False
PREVIOUS_LAP_SPLITS_DECAY_TIME = 10000
