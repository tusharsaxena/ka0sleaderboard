#!/usr/bin/env python
# -*- coding: utf-8 -*-

# -----------------------------------------------------------------------------
# Title       : application.py
# Author      : aDd1kTeD2Ka0s (add1kted2ka0s@gmail.com)
# Date        : 20-Jun-2014
# Description : Ka0s Leaderboard - Main AC application
# -----------------------------------------------------------------------------

# -------------------------------------
# Imports
# -------------------------------------

import ac
import os
from .gui.widgets import Control, Grid, time_to_string, ToggleableLabelAdapter
from .gui.colors import RGB, FloatRGB
from .settings import Settings
from .sim_info import info
from .utils import log
from .opponents import OpponentsDelta
from .delta_roc import roc_to_color

# -------------------------------------
# Globals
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

N_COLUMNS_TEXTS = ["  <<  ", "  <<  ", "  <<  ", "  <<  ", "  <<  ", "  <<  ", "  <<  ", "  <<  "]
N_COLUMNS_VALUES = [12, 11, 10, 9, 8, 7, 6, 5]

# LAP_TIME_MODE_TEXTS = ["Best lap", "Curr. lap", "Last lap"]
# LAP_TIME_MODE_VALUES = ["best_lap", "current_lap", "last_lap"]

NUMBER_ROWS_VARIANTS = [2, 3, 4, 5, 6, 7, 8, 9, 10]

DEFAULT_SETTINGS = {"number_of_positions": 5,"number_of_columns": 12,"lap_time_mode": "best_lap"}

# -------------------------------------
class Ka0sLeaderboardApp(Control):
# -------------------------------------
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
	HEADER_ROWS = 2

	# -------------------------------------
	def __init__(self):
	# -------------------------------------
		app_id = ac.newApp(NAME)
		Control.app_id = app_id
		super().__init__(app_id)
		self._save_dir = os.path.join(os.path.expanduser("~"), ".AssetoCorsaKa0sLeaderboard")
		self.settings = Settings(os.path.join(self._save_dir, "settings.json"), DEFAULT_SETTINGS, auto_save=True)
		self.ops_delta = OpponentsDelta(best_mode=False)

	# -------------------------------------
	def on_startup(self, ac_version):
	# -------------------------------------
		log("On startup, session: {}".format(info.graphics.session))
		n_labels = self.HEADER_ROWS + max(NUMBER_ROWS_VARIANTS)
		self.grid_top_offset = TOP_OFFSET + BORDER * 2
		self.max_height = self.grid_top_offset + ROW_HEIGHT * n_labels
		self.set_size(WIDTH, self.max_height).hide_icon().hide_title() \
			.set_bg_opacity(WINDOW_OPACITY) \
			.set_border(0)

		self.grid = Grid(n_labels, len(COL_WIDTHS), ROW_HEIGHT, COL_WIDTHS, font_size=FONT_SIZE, x=BORDER, y=BORDER + TOP_OFFSET)
		self.mode_label = ToggleableLabelAdapter(self.grid.rows[0][0], DELTA_MODE_TEXTS, DELTA_MODE_VALUES)
		self.mode_label.add_click_listener(toggle_mode)
		self.columns_label = ToggleableLabelAdapter(self.grid.rows[0][self.COL_CAR], N_COLUMNS_TEXTS, N_COLUMNS_VALUES)
		self.columns_label.add_click_listener(toggle_columns)
		# self.lap_mode_label = ToggleableLabelAdapter(self.grid.rows[1][self.COL_BEST_LAP],
		# LAP_TIME_MODE_TEXTS, LAP_TIME_MODE_VALUES)
		#self.lap_mode_label.add_click_listener(toggle_lap_time)
		self.pos_count_label = ToggleableLabelAdapter(self.grid.rows[0][self.COL_NAME],
			["#"] * len(NUMBER_ROWS_VARIANTS), NUMBER_ROWS_VARIANTS)
		self.pos_count_label.add_click_listener(toggle_pos_count)

		#for toggleable in self.mode_label, self.columns_label, self.lap_mode_label, self.pos_count_label:
		for toggleable in self.mode_label, self.columns_label, self.pos_count_label:
			toggleable.set_bg_color(COLOR_TOGGLEABLE).set_bg_opacity(WINDOW_OPACITY)

		self.pos_count_label.current_value = self.settings["number_of_positions"]
		self.columns_label.current_value = self.settings["number_of_columns"]
		# self.lap_mode_label.current_value = self.settings["lap_time_mode"]

		#self.lap_status_label = self.grid.rows[0][self.COL_COMPLETION]
		#self.lap_status_label.align("right")
		self.grid.set_texts(1, "#", "Name", "Car", "Laps", "Completion", "+Lead", "+Prev", "+You", "Splits", "Curr", "Last", "Best")
		for cols in self.grid.rows[self.HEADER_ROWS:]:
			# cols[self.COL_POSITION].align("right")
			pass
		self.update_grid_visibility()
		return NAME

	# -------------------------------------
	def on_update(self, dt):
	# -------------------------------------
		self.refresh_opacity()
		self.ops_delta.on_update(dt)

		# number_of_laps = info.graphics.numberOfLaps if info.graphics.numberOfLaps > 0 else "-"
		# self.lap_status_label.set_text(
		#    "{} Lap: {}/{}".format(
		#        time_left_as_string(),
		#        self.ops_delta.race_statuses[0].completed_laps, number_of_laps
		#    )
		#)
		opponents = self.ops_delta.calc_deltas(dt, include_leader=True, limit=self.pos_count_label.current_value)
		# lap_mode = self.lap_mode_label.current_value
		for i, cols in enumerate(self.grid.rows[self.HEADER_ROWS:]):
			if i >= len(opponents):
				self.grid.clear_row(i + self.HEADER_ROWS)
				continue
			opponent = opponents[i]
			delta = "%04.2f" % abs(opponent.delta) if opponent.delta is not None else "-.--"
			sign = +1 if opponent.delta is not None and opponent.delta > 0 else -1
			if opponent.id == 0:
				delta_color = position_color = row_color = COLOR_SELF
			else:
				row_color = COLOR_TEXT
				position_color = COLOR_LEAD if sign > 0 else COLOR_LOOSE
				if COLORING_MODE == MODE_ROC_DELTA_FULL:
					delta_color = FloatRGB(*roc_to_color(opponent.roc, ROC_FACTOR))
				elif COLORING_MODE == MODE_ROC_DELTA_ONLY_DIRECTION:
					delta_color = COLOR_LEAD if opponent.roc >= 0 else COLOR_LOOSE
				else:
					delta_color = position_color
			rs = self.ops_delta.race_statuses[opponent.id]
			cols[self.COL_POSITION].set_text("%-2d" % (opponent.grid_pos + 1)).set_color(position_color)
			# cols[self.COL_SIGN].set_text("+" if sign > 0 else "-").set_color(delta_color)
			cols[self.COL_DIFF_LEAD].set_text('+' + delta).set_color(delta_color)
			cols[self.COL_DIFF_PREV].set_text('+' + delta).set_color(delta_color)
			cols[self.COL_DIFF_YOU].set_text('+' + delta).set_color(delta_color)
			cols[self.COL_NAME].set_text(rs.driver_name).set_color(row_color)
			cols[self.COL_CAR].set_text(rs.car_name).set_color(row_color)
			col_split_formatted_string = '%d %s' % (rs.inprogress_split, str(rs.live_splits))
			cols[self.COL_SPLITS].set_text(col_split_formatted_string).set_color(row_color)
			col_laps_formatted_string = '%02d/%02d' % (rs.completed_laps, rs.number_of_laps)
			cols[self.COL_LAPS].set_text(col_laps_formatted_string).set_color(row_color)
			col_completion_formatted_string = '%02.2f|%05.2f%%' % (round((rs.completed_laps + rs.position), 2), round(rs.completion, 2))
			cols[self.COL_COMPLETION].set_text(col_completion_formatted_string).set_color(row_color)
			cols[self.COL_CURR_LAP].set_text(time_to_string(rs.current_lap)).set_color(row_color)
			cols[self.COL_LAST_LAP].set_text(time_to_string(rs.last_lap)).set_color(row_color)
			cols[self.COL_BEST_LAP].set_text(time_to_string(rs.best_lap)).set_color(row_color)

	# -------------------------------------
	def toggle_mode(self):
	# -------------------------------------
		log("Toggle mode")
		self.mode_label.toggle()
		self.ops_delta.toggle_mode(self.mode_label.current_value)

	# -------------------------------------
	def toggle_columns(self):
	# -------------------------------------
		self.columns_label.toggle()
		self.settings["number_of_columns"] = self.columns_label.current_value
		self.update_grid_visibility()

	# -------------------------------------
	# def toggle_lap_time(self):
	# -------------------------------------
	# self.lap_mode_label.toggle()
	#    self.settings["lap_time_mode"] = self.lap_mode_label.current_value

	# -------------------------------------
	def toggle_pos_count(self):
	# -------------------------------------
		self.pos_count_label.toggle()
		self.settings["number_of_positions"] = self.pos_count_label.current_value
		self.update_grid_visibility()

	# -------------------------------------
	def update_grid_visibility(self):
	# -------------------------------------
		for i in range(self.pos_count_label.current_value + self.HEADER_ROWS, len(self.grid.rows)):
			self.grid.hide_row(i)
		for i in range(self.HEADER_ROWS, self.pos_count_label.current_value + self.HEADER_ROWS):
			self.grid.show_row(i)
		self.set_size(self.size.x, self.grid.height + self.grid_top_offset)

		for i in range(self.columns_label.current_value, len(self.grid.rows[0])):
			self.grid.hide_column(i)
		for i in range(self.COL_DIFF_LEAD, self.columns_label.current_value):
			self.grid.show_column(i)
		self.set_size(self.grid.width + BORDER + PIN_WIDTH, self.size.y)

# AC doesn't allow do bind callbacks to methods or lambdas :(
# -------------------------------------
def toggle_mode(*args):
# -------------------------------------
	app.toggle_mode()

# -------------------------------------
def toggle_columns(*args):
# -------------------------------------
	app.toggle_columns()

# -------------------------------------
# def toggle_lap_time(*args):
# -------------------------------------
	# app.toggle_lap_time()

# -------------------------------------
def toggle_pos_count(*args):
# -------------------------------------
	app.toggle_pos_count()

# -------------------------------------
def time_left_as_string():
# -------------------------------------
	try:
		return time_to_string(int(info.graphics.sessionTimeLeft), include_ms=False)
	except OverflowError:
		return "inf"

# -------------------------------------
# Main
# -------------------------------------
app = Ka0sLeaderboardApp()
