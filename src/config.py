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
HEADER_ROWS = 1
INCLUDE_LEADER = True
DELTA_MODE_TEXTS = ["R", "H"]
DELTA_MODE_VALUES = [False, True]

# Colors
COLOR_TEXT = RGB(255, 255, 255)
COLOR_SELF = RGB(245, 245, 103)
COLOR_TOGGLEABLE = RGB(85, 171, 140)

# Column Settings
COL_SETTINGS = {
	'COL_POSITION': {
		'label': '#',
		'width': 2,
		'align': 'left'
	},
	'COL_NAME': {
		'label': 'Name',
		'width': 18,
		'align': 'left'
	},
	'COL_CAR': {
		'label': 'Car',
		'width': 15,
		'align': 'left'
	},
	'COL_LAPS': {
		'label': 'Laps',
		'width': 8,
		'align': 'left'
	},
	'COL_COMPLETION_LAP': {
		'label': 'Lap %',
		'width': 8,
		'align': 'left'
	},
	'COL_COMPLETION_RACE': {
		'label': 'Race %',
		'width': 8,
		'align': 'left'
	},
	'COL_DIFF_LEAD': {
		'label': 'Lead',
		'width': 9,
		'align': 'left'
	},
	'COL_DIFF_PREV': {
		'label': 'Prev',
		'width': 9,
		'align': 'left'
	},
	'COL_DIFF_YOU': {
		'label': 'You',
		'width': 9,
		'align': 'left'
	},
	'COL_SPLIT': {
		'label': 'S',
		'width': 8,
		'align': 'left'
	},
	'COL_CURR_LAP': {
		'label': 'Curr',
		'width': 9,
		'align': 'left'
	},
	'COL_LAST_LAP': {
		'label': 'Last',
		'width': 9,
		'align': 'left'
	},
	'COL_BEST_LAP': {
		'label': 'Best',
		'width': 9,
		'align': 'left'
	},
	'COL_MISC': {
		'label': 'Misc',
		'width': 30,
		'align': 'left'
	}
}

#COLUMN_LAYOUT = ['COL_POSITION', 'COL_NAME', 'COL_CAR']
#COLUMN_LAYOUT = ['COL_POSITION', 'COL_NAME', 'COL_CAR', 'COL_LAPS', 'COL_COMPLETION_LAP', 'COL_COMPLETION_RACE', 'COL_SPLIT', 'COL_CURR_LAP', 'COL_LAST_LAP', 'COL_BEST_LAP']
COLUMN_LAYOUT = ['COL_POSITION', 'COL_NAME', 'COL_CAR', 'COL_LAPS', 'COL_COMPLETION_LAP', 'COL_COMPLETION_RACE', 'COL_DIFF_LEAD', 'COL_DIFF_PREV', 'COL_DIFF_YOU', 'COL_SPLIT', 'COL_CURR_LAP', 'COL_LAST_LAP', 'COL_BEST_LAP']
#COLUMN_LAYOUT = ['COL_POSITION', 'COL_NAME', 'COL_CAR', 'COL_LAPS', 'COL_COMPLETION_LAP', 'COL_COMPLETION_RACE', 'COL_DIFF_LEAD', 'COL_DIFF_PREV', 'COL_DIFF_YOU', 'COL_SPLIT', 'COL_CURR_LAP', 'COL_LAST_LAP', 'COL_BEST_LAP', 'COL_MISC']

# Derive grid specific settings to be used by the app
COLUMN_WIDTHS = tuple()
WIDTH = BORDER + PIN_WIDTH
COLUMN_LABELS = tuple()
COLUMN_POSITIONS = dict()
SPLIT_COUNT = len(ac.getCurrentSplits(0))
column_counter = 0

for entry_id in COLUMN_LAYOUT:
	#for entry_id, entry in COL_SETTINGS.items():
	entry = COL_SETTINGS[entry_id]
	if entry_id == 'COL_SPLIT':
		for i in range(SPLIT_COUNT):
			COLUMN_WIDTHS += (X * entry['width'],)
			WIDTH += (X * entry['width'])
			COLUMN_LABELS += (entry['label'] + str(i + 1),)
			COLUMN_POSITIONS[entry_id + '_' + str(i + 1)] = column_counter
			column_counter += 1
	else:
		COLUMN_WIDTHS += (X * entry['width'],)
		WIDTH += (X * entry['width'])
		COLUMN_LABELS += (entry['label'],)
		COLUMN_POSITIONS[entry_id] = column_counter
		column_counter += 1

N_COLUMNS_VALUES = range(0, len(COLUMN_LABELS) + 1)[::-1]
N_COLUMNS_TEXTS = ["<<"] * len(COLUMN_LABELS)

NUMBER_ROWS_VARIANTS = range(2, 11)
N_LABELS = HEADER_ROWS + max(NUMBER_ROWS_VARIANTS)
GRID_TOP_OFFSET = TOP_OFFSET + BORDER * 2
MAX_HEIGHT = GRID_TOP_OFFSET + ROW_HEIGHT * N_LABELS

DEFAULT_NUMBER_OF_ROWS = 5
DEFAULT_NUMBER_OF_COLUMNS = len(COLUMN_LABELS)
DEFAULT_SETTINGS = {"number_of_rows": DEFAULT_NUMBER_OF_ROWS, "number_of_columns": DEFAULT_NUMBER_OF_COLUMNS}

"""
log('COLUMN_WIDTHS : %s' % str(COLUMN_WIDTHS))
log('WIDTH : %d' % (WIDTH))
log('COLUMN_LABELS : %s' % (str(COLUMN_LABELS)))
log('N_COLUMNS_VALUES : %s' % (str(N_COLUMNS_VALUES)))
log('NUMBER_ROWS_VARIANTS : %s' % (str(NUMBER_ROWS_VARIANTS)))
log('N_LABELS : %s' % (str(N_LABELS)))
log('COLUMN_POSITIONS : %s' % (str(COLUMN_POSITIONS)))
log('SPLIT_COUNT : %d' % (SPLIT_COUNT))
"""

# -------------------------------------
# race_status.py
# -------------------------------------

PREVIOUS_LAP_SPLITS_DECAY = False
PREVIOUS_LAP_SPLITS_DECAY_TIME = 10000
