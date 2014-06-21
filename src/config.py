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

# -------------------------------------
# User Settings
# -------------------------------------

# ----------- App Settings ------------
# Name of the App
# You should not really need to change this =)
NAME = "Ka0s Leaderboard"

# Toggle whether to always include the leader [True|False]
INCLUDE_LEADER = True

# Number of rows to display in the app (excluding the header)
NUMBER_OF_ROWS = 5

# Toggle whether to keep previous previous lap splits for some time [True|False]
# True  : Resets previous lap splits 'PREVIOUS_LAP_SPLITS_DECAY_TIME' milliseconds after starting a new lap
# False : Keeps previous lap splits until you reach that sector
PREVIOUS_LAP_SPLITS_DECAY = False

# Time period (millseconds) to keep previous laps splits when PREVIOUS_LAP_SPLITS_DECAY = True
PREVIOUS_LAP_SPLITS_DECAY_TIME = 10000

# ---------- Window Settings ----------
# Window opacity
WINDOW_OPACITY = 0.7

# Font Size
FONT_SIZE = 14

# Approximate letter width
# You would need to adjust the divisor if you change FONT_SIZE
LETTER_WIDTH = FONT_SIZE / 1.8

# Row Height (should be greater than FONT_SIZE)
ROW_HEIGHT = 16

# Border (in pixels)
BORDER = 10

# Top Offset (in pixels)
TOP_OFFSET = 0

# Pin Width (in pixels)
PIN_WIDTH = 40

# -------------- Colors ---------------
# Text color for player
COLOR_SELF = RGB(245, 245, 103)

# Text color for opponents
COLOR_TEXT = RGB(255, 255, 255)

# Background color for header
COLOR_HEADER = RGB(85, 171, 140)

# ---------- Column Settings ----------
# Defines the available columns
#	'<COLUMN_NAME>': {          # <COLUMN_NAME> = Identifier used in the code
#		'label': '<LABEL>',     # <LABEL> = Display label for column header
#		'width': <WIDTH>,       # <WIDTH> = Width of column (in characters, not pixels)
#		'align': '<ALIGNMENT>'  # <ALIGNMENT> = [left|center|right]
#	},
# Note : 1. You can _NOT_ create a new column without corresponding changes in the code
#      : 2. You can play around with the label,width and alignment fields to suit your needs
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
		'align': 'right'
	},
	'COL_COMPLETION_LAP': {
		'label': 'Lap %',
		'width': 8,
		'align': 'right'
	},
	'COL_COMPLETION_RACE': {
		'label': 'Race %',
		'width': 8,
		'align': 'right'
	},
	'COL_DIFF_LEAD': {
		'label': '+Lead',
		'width': 8,
		'align': 'right'
	},
	'COL_DIFF_PREV': {
		'label': '+Prev',
		'width': 8,
		'align': 'right'
	},
	'COL_DIFF_YOU': {
		'label': '+You',
		'width': 8,
		'align': 'right'
	},
	'COL_SPLIT': {
		'label': 'S',
		'width': 7,
		'align': 'right'
	},
	'COL_CURR_LAP': {
		'label': 'Curr',
		'width': 8,
		'align': 'right'
	},
	'COL_LAST_LAP': {
		'label': 'Last',
		'width': 8,
		'align': 'right'
	},
	'COL_BEST_LAP': {
		'label': 'Best',
		'width': 8,
		'align': 'right'
	},
	'COL_MISC': {
		'label': 'Misc',
		'width': 30,
		'align': 'left'
	}
}

# Defines which columns are shown and the order in which they are shown in the app window
#COLUMN_LAYOUT = ['COL_POSITION', 'COL_NAME', 'COL_CAR']
#COLUMN_LAYOUT = ['COL_POSITION', 'COL_NAME', 'COL_CAR', 'COL_LAPS', 'COL_COMPLETION_LAP', 'COL_COMPLETION_RACE', 'COL_SPLIT', 'COL_CURR_LAP', 'COL_LAST_LAP', 'COL_BEST_LAP']
COLUMN_LAYOUT = ['COL_POSITION', 'COL_NAME', 'COL_CAR', 'COL_LAPS', 'COL_COMPLETION_LAP', 'COL_COMPLETION_RACE', 'COL_DIFF_LEAD', 'COL_DIFF_PREV', 'COL_DIFF_YOU', 'COL_SPLIT', 'COL_CURR_LAP', 'COL_LAST_LAP', 'COL_BEST_LAP']
#COLUMN_LAYOUT = ['COL_POSITION', 'COL_NAME', 'COL_CAR', 'COL_LAPS', 'COL_COMPLETION_LAP', 'COL_COMPLETION_RACE', 'COL_DIFF_LEAD', 'COL_DIFF_PREV', 'COL_DIFF_YOU', 'COL_SPLIT', 'COL_CURR_LAP', 'COL_LAST_LAP', 'COL_BEST_LAP', 'COL_MISC']

# -------------------------------------
# Derived Settings
# !!! DO NOT MODIFY THIS !!!
# -------------------------------------
HEADER_ROWS = 1
COLUMN_LABELS = tuple()
COLUMN_WIDTHS = tuple()
COLUMN_ALIGNS = tuple()
MAX_WIDTH = BORDER + PIN_WIDTH
COLUMN_POSITIONS = dict()
SPLIT_COUNT = len(ac.getCurrentSplits(0))
column_counter = 0

for entry_id in COLUMN_LAYOUT:
	entry = COL_SETTINGS[entry_id]
	if entry_id == 'COL_SPLIT':
		for i in range(SPLIT_COUNT):
			COLUMN_LABELS += (entry['label'] + str(i + 1),)
			COLUMN_WIDTHS += (LETTER_WIDTH * entry['width'],)
			COLUMN_ALIGNS += (entry['align'],)
			COLUMN_POSITIONS[entry_id + '_' + str(i + 1)] = column_counter
			MAX_WIDTH += (LETTER_WIDTH * entry['width'])
			column_counter += 1
	else:
		COLUMN_LABELS += (entry['label'],)
		COLUMN_WIDTHS += (LETTER_WIDTH * entry['width'],)
		COLUMN_ALIGNS += (entry['align'],)
		COLUMN_POSITIONS[entry_id] = column_counter
		MAX_WIDTH += (LETTER_WIDTH * entry['width'])
		column_counter += 1

del column_counter

N_COLUMNS_VALUES = range(0, len(COLUMN_LABELS) + 1)[::-1]
N_COLUMNS_TEXTS = ["<<"] * len(COLUMN_LABELS)

NUMBER_ROWS_VARIANTS = range(2, 11)
N_LABELS = HEADER_ROWS + max(NUMBER_ROWS_VARIANTS)
GRID_TOP_OFFSET = TOP_OFFSET + BORDER * 2
MAX_HEIGHT = GRID_TOP_OFFSET + ROW_HEIGHT * N_LABELS

DEFAULT_NUMBER_OF_ROWS = NUMBER_OF_ROWS
DEFAULT_NUMBER_OF_COLUMNS = len(COLUMN_LABELS)
DEFAULT_SETTINGS = {"number_of_rows": DEFAULT_NUMBER_OF_ROWS, "number_of_columns": DEFAULT_NUMBER_OF_COLUMNS}
