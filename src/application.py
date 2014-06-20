#!/usr/bin/env python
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

import ac
import os

from .config import *
#from .delta_roc import roc_to_color
#from .gui.colors import FloatRGB
from .gui.widgets import Control, Grid, time_to_string, ToggleableLabelAdapter
from .opponents import OpponentsDelta
from .settings import Settings
from .sim_info import info
from .utils import log

# -------------------------------------
class Ka0sLeaderboardApp(Control):
# -------------------------------------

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

		self.set_size(WIDTH, MAX_HEIGHT).hide_icon().hide_title().set_bg_opacity(WINDOW_OPACITY).set_border(0)
		self.grid = Grid(N_LABELS, len(COL_WIDTHS), ROW_HEIGHT, COL_WIDTHS, font_size=FONT_SIZE, x=BORDER, y=BORDER + TOP_OFFSET)

		self.mode_label = ToggleableLabelAdapter(self.grid.rows[0][0], DELTA_MODE_TEXTS, DELTA_MODE_VALUES)
		self.mode_label.add_click_listener(toggle_mode)

		self.columns_label = ToggleableLabelAdapter(self.grid.rows[0][COL_CAR], N_COLUMNS_TEXTS, N_COLUMNS_VALUES)
		self.columns_label.add_click_listener(toggle_columns)

		self.pos_count_label = ToggleableLabelAdapter(self.grid.rows[0][COL_NAME], ["#"] * len(NUMBER_ROWS_VARIANTS), NUMBER_ROWS_VARIANTS)
		self.pos_count_label.add_click_listener(toggle_pos_count)

		for toggleable in self.mode_label, self.columns_label, self.pos_count_label:
			toggleable.set_bg_color(COLOR_TOGGLEABLE).set_bg_opacity(WINDOW_OPACITY)

		self.pos_count_label.current_value = self.settings["number_of_positions"]
		self.columns_label.current_value = self.settings["number_of_columns"]

		self.grid.set_texts(1, "#", "Name", "Car", "Laps", "Compl", "+", "Lead", "+", "Prev", "+", "You", "Splits", "Curr", "Last", "Best", "Misc")
		for cols in self.grid.rows[HEADER_ROWS:]:
			cols[COL_SIGN_LEAD].align("center")
			cols[COL_SIGN_PREV].align("center")
			cols[COL_SIGN_YOU].align("center")
		self.update_grid_visibility()

		return NAME

	# -------------------------------------
	def on_update(self, dt):
	# -------------------------------------
		self.refresh_opacity()
		self.ops_delta.on_update(dt)

		opponents = self.ops_delta.calc_deltas(dt, include_leader=True, limit=self.pos_count_label.current_value)

		for i, cols in enumerate(self.grid.rows[HEADER_ROWS:]):

			if i >= len(opponents):
				self.grid.clear_row(i + HEADER_ROWS)
				continue

			opponent = opponents[i]
			sign_lead = '+' if opponent.delta_lead is not None and opponent.delta_lead >= 0 else '-'
			delta_lead = "%07.3f" % abs(opponent.delta_lead) if opponent.delta_lead is not None else "+000.000"
			sign_prev = '+' if opponent.delta_prev is not None and opponent.delta_prev >= 0 else '-'
			delta_prev = "%07.3f" % abs(opponent.delta_prev) if opponent.delta_prev is not None else "+000.000"
			sign_you = '+' if opponent.delta_you is not None and opponent.delta_you >= 0 else '-'
			delta_you = "%07.3f" % abs(opponent.delta_you) if opponent.delta_you is not None else "+000.000"

			if opponent.id == 0:
				#delta_color_lead = delta_color_prev = delta_color_you = position_color = row_color = COLOR_SELF
				row_color = COLOR_SELF
			else:
				row_color = COLOR_TEXT
				#position_color = COLOR_LEAD if sign > 0 else COLOR_LOOSE
				"""
				if COLORING_MODE == MODE_ROC_DELTA_FULL:
					delta_color_lead = FloatRGB(*roc_to_color(opponent.roc_lead, ROC_FACTOR))
					delta_color_prev = FloatRGB(*roc_to_color(opponent.roc_prev, ROC_FACTOR))
					delta_color_you = FloatRGB(*roc_to_color(opponent.roc_you, ROC_FACTOR))
				elif COLORING_MODE == MODE_ROC_DELTA_ONLY_DIRECTION:
					delta_color_lead = COLOR_LEAD if opponent.roc_lead >= 0 else COLOR_LOOSE
					delta_color_prev = COLOR_LEAD if opponent.roc_prev >= 0 else COLOR_LOOSE
					delta_color_you = COLOR_LEAD if opponent.roc_you >= 0 else COLOR_LOOSE
				else:
					delta_color_lead = position_color
					delta_color_prev = position_color
					delta_color_you = position_color
				"""

			rs = self.ops_delta.race_statuses[opponent.id]

			# Set label texts
			cols[COL_POSITION].set_text("%-2d" % (opponent.grid_pos + 1)).set_color(row_color)
			cols[COL_NAME].set_text(rs.driver_name).set_color(row_color)
			cols[COL_CAR].set_text(rs.car_name).set_color(row_color)
			col_laps_formatted_string = '%03d/%03d' % (rs.completed_laps, rs.number_of_laps)
			cols[COL_LAPS].set_text(col_laps_formatted_string).set_color(row_color)
			col_completion_formatted_string = '%06.2f%%' % (rs.completion)
			log(str(rs.completion) + ' | ' +col_completion_formatted_string)
			cols[COL_COMPLETION].set_text(col_completion_formatted_string).set_color(row_color)
			cols[COL_SIGN_LEAD].set_text(sign_lead).set_color(row_color)
			cols[COL_DIFF_LEAD].set_text(delta_lead).set_color(row_color)
			cols[COL_SIGN_PREV].set_text(sign_prev).set_color(row_color)
			cols[COL_DIFF_PREV].set_text(delta_prev).set_color(row_color)
			cols[COL_SIGN_YOU].set_text(sign_you).set_color(row_color)
			cols[COL_DIFF_YOU].set_text(delta_you).set_color(row_color)
			col_splits_formatted_string = '%s' % (str(rs.live_splits))
			cols[COL_SPLITS].set_text(col_splits_formatted_string).set_color(row_color)
			cols[COL_CURR_LAP].set_text(time_to_string(rs.current_lap)).set_color(row_color)
			cols[COL_LAST_LAP].set_text(time_to_string(rs.last_lap)).set_color(row_color)
			cols[COL_BEST_LAP].set_text(time_to_string(rs.best_lap)).set_color(row_color)
			col_misc_formatted_string = '%d | %05.2f' % (rs.inprogress_split, round((rs.completed_laps + rs.position), 2))
			cols[COL_MISC].set_text(col_misc_formatted_string).set_color(row_color)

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
	def toggle_pos_count(self):
	# -------------------------------------
		self.pos_count_label.toggle()
		self.settings["number_of_positions"] = self.pos_count_label.current_value
		self.update_grid_visibility()

	# -------------------------------------
	def update_grid_visibility(self):
	# -------------------------------------
		for i in range(self.pos_count_label.current_value + HEADER_ROWS, len(self.grid.rows)):
			self.grid.hide_row(i)
		for i in range(HEADER_ROWS, self.pos_count_label.current_value + HEADER_ROWS):
			self.grid.show_row(i)
		self.set_size(self.size.x, self.grid.height + GRID_TOP_OFFSET)

		for i in range(self.columns_label.current_value, len(self.grid.rows[0])):
			self.grid.hide_column(i)
		for i in range(COL_DIFF_LEAD, self.columns_label.current_value):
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
