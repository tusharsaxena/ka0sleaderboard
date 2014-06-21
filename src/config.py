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
from .utils import log

# -------------------------------------
# application.py
# -------------------------------------

NAME = "Ka0s Leaderboard"
WINDOW_OPACITY = 0.7
FONT_SIZE = 12
X = FONT_SIZE / 1.8  # approx letter width
ROW_HEIGHT = 16
BORDER = 5
TOP_OFFSET = 0
PIN_WIDTH = 10
HEADER_ROWS = 2
INCLUDE_LEADER = True
DELTA_MODE_TEXTS = ["R", "H"]
DELTA_MODE_VALUES = [False, True]

# Colors
COLOR_TEXT = RGB(255, 255, 255)
COLOR_SELF = RGB(245, 245, 103)
COLOR_TOGGLEABLE = RGB(85, 171, 140)

# Column Settings
COL_SETTINGS = [
	{
	'id': 'COL_POSITION',
	'label': '#',
	'width': 2,
	'align':'left'
	},
	{
	'id': 'COL_NAME',
	'label': 'Name',
	'width': 18,
	'align':'left'
	},
	{
	'id': 'COL_CAR',
	'label': 'Car',
	'width': 15,
	'align':'left'
	},
	{
	'id': 'COL_LAPS',
	'label': 'Laps',
	'width': 8,
	'align':'left'
	},
	{
	'id': 'COL_COMPLETION',
	'label': 'Compl',
	'width': 8,
	'align':'left'
	},
	{
	'id': 'COL_DIFF_LEAD',
	'label': 'Lead',
	'width': 9,
	'align':'left'
	},
	{
	'id': 'COL_DIFF_PREV',
	'label': 'Prev',
	'width': 9,
	'align':'left'
	},
	{
	'id': 'COL_DIFF_YOU',
	'label': 'You',
	'width': 9,
	'align':'left'
	},
	{
	'id': 'COL_SPLIT',
	'label': 'S',
	'width': 8,
	'align':'left'
	},
	{
	'id': 'COL_CURR_LAP',
	'label': 'Curr',
	'width': 9,
	'align':'left'
	},
	{
	'id': 'COL_LAST_LAP',
	'label': 'Last',
	'width': 9,
	'align':'left'
	},
	{
	'id': 'COL_BEST_LAP',
	'label': 'Best',
	'width': 9,
	'align':'left'
	},
	{
	'id': 'COL_MISC',
	'label': 'Misc',
	'width': 30,
	'align':'left'
	}
]

COL_WIDTHS = tuple()
WIDTH = BORDER + PIN_WIDTH
COL_LABELS = tuple()
COL_POSITIONS = dict()
SPLIT_COUNT = len(ac.getCurrentSplits(0))
column_counter = 0
for entry in COL_SETTINGS:
	if entry['id'] == 'COL_SPLIT':
		for i in range(SPLIT_COUNT):
			COL_WIDTHS += (X * entry['width'],)
			WIDTH += (X * entry['width'])
			COL_LABELS += (entry['label'] + str(i + 1),)
			COL_POSITIONS[entry['id'] + '_' + str(i + 1)] = column_counter
			column_counter += 1
	else:
		COL_WIDTHS += (X * entry['width'],)
		WIDTH += (X * entry['width'])
		COL_LABELS += (entry['label'],)
		COL_POSITIONS[entry['id']] = column_counter
		column_counter += 1

N_COLUMNS_VALUES = range(5, len(COL_LABELS) + 1)[::-1]
N_COLUMNS_TEXTS = ["<<"] * len(COL_LABELS)

NUMBER_ROWS_VARIANTS = range(2, 11)
N_LABELS = HEADER_ROWS + max(NUMBER_ROWS_VARIANTS)
GRID_TOP_OFFSET = TOP_OFFSET + BORDER * 2
MAX_HEIGHT = GRID_TOP_OFFSET + ROW_HEIGHT * N_LABELS

DEFAULT_SETTINGS = {"number_of_positions": 5, "number_of_columns": len(COL_LABELS)}

log('COL_WIDTHS : %s' % str(COL_WIDTHS))
log('WIDTH : %d' % (WIDTH))
log('COL_LABELS : %s' % (str(COL_LABELS)))
log('N_COLUMNS_VALUES : %s' % (str(N_COLUMNS_VALUES)))
log('NUMBER_ROWS_VARIANTS : %s' % (str(NUMBER_ROWS_VARIANTS)))
log('N_LABELS : %s' % (str(N_LABELS)))
log('COL_POSITIONS : %s' % (str(COL_POSITIONS)))
log('SPLIT_COUNT : %d' % (SPLIT_COUNT))

# -------------------------------------
# race_status.py
# -------------------------------------

PREVIOUS_LAP_SPLITS_DECAY = False
PREVIOUS_LAP_SPLITS_DECAY_TIME = 10000
