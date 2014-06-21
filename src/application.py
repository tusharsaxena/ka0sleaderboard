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

import ac
import os

from .config import *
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
		self.number_of_rows = DEFAULT_NUMBER_OF_ROWS
		self._save_dir = os.path.join(os.path.expanduser("~"), ".AssettoCorsaKa0sLeaderboard")
		self.settings = Settings(os.path.join(self._save_dir, "settings.json"), DEFAULT_SETTINGS, auto_save=True)
		self.ops_delta = OpponentsDelta(best_mode=False)

	# -------------------------------------
	def on_startup(self, ac_version):
		# -------------------------------------
		self.set_size(WIDTH, MAX_HEIGHT).hide_icon().hide_title().set_bg_opacity(WINDOW_OPACITY).set_border(0)
		self.grid = Grid(N_LABELS, len(COLUMN_WIDTHS), ROW_HEIGHT, COLUMN_WIDTHS, font_size=FONT_SIZE, x=BORDER, y=BORDER + TOP_OFFSET)

		#self.mode_label = ToggleableLabelAdapter(self.grid.rows[0][1], DELTA_MODE_TEXTS, DELTA_MODE_VALUES)
		#self.mode_label.add_click_listener(toggle_mode)

		#self.columns_label = ToggleableLabelAdapter(self.grid.rows[0][COLUMN_POSITIONS['COL_CAR']], N_COLUMNS_TEXTS, N_COLUMNS_VALUES)
		#self.columns_label.add_click_listener(toggle_columns)

		#if 'COL_POSITION' in COLUMN_POSITIONS:
		#	self.pos_count_label = ToggleableLabelAdapter(self.grid.rows[0][COLUMN_POSITIONS['COL_POSITION']], ["#"] * len(NUMBER_ROWS_VARIANTS), NUMBER_ROWS_VARIANTS)
		#	self.pos_count_label.add_click_listener(toggle_pos_count)
		#	self.pos_count_label.set_bg_color(COLOR_TOGGLEABLE).set_bg_opacity(WINDOW_OPACITY)

		#for toggleable in self.mode_label, self.columns_label, self.pos_count_label:
		#for toggleable in self.mode_label, self.pos_count_label:
		#for toggleable in [self.pos_count_label]:
		#	toggleable.set_bg_color(COLOR_TOGGLEABLE).set_bg_opacity(WINDOW_OPACITY)

		# Load Settings
		#self.pos_count_label.current_value = self.settings["number_of_positions"]
		#self.columns_label.current_value = self.settings["number_of_columns"]
		#self.pos_count_label.current_value = DEFAULT_SETTINGS["number_of_positions"]
		#self.columns_label.current_value = DEFAULT_SETTINGS["number_of_columns"]

		# Set column labels
		self.grid.set_texts(*((0,) + COLUMN_LABELS))

		#for cols in self.grid.rows[HEADER_ROWS:]:
		#cols[COL_SIGN_LEAD].align("center")
		#cols[COL_SIGN_PREV].align("center")
		#cols[COL_SIGN_YOU].align("center")
		self.update_grid_visibility()

		return NAME

	# -------------------------------------
	def on_update(self, dt):
		# -------------------------------------

		self.refresh_opacity()
		self.ops_delta.on_update(dt)

		opponents = self.ops_delta.calc_deltas(dt, include_leader=True, limit=self.number_of_rows)

		for i, cols in enumerate(self.grid.rows[HEADER_ROWS:]):

			if i >= len(opponents):
				self.grid.clear_row(i + HEADER_ROWS)
				continue

			opponent = opponents[i]
			rs = self.ops_delta.race_statuses[opponent.id]

			if opponent.id == 0:
				row_color = COLOR_SELF
			else:
				row_color = COLOR_TEXT

			# Set label texts
			if 'COL_POSITION' in COLUMN_POSITIONS:
				formatted_string = "%-2d" % (opponent.grid_pos + 1)
				cols[COLUMN_POSITIONS['COL_POSITION']].set_text(formatted_string).set_color(row_color)
			if 'COL_NAME' in COLUMN_POSITIONS:
				cols[COLUMN_POSITIONS['COL_NAME']].set_text(rs.driver_name).set_color(row_color)
			if 'COL_CAR' in COLUMN_POSITIONS:
				cols[COLUMN_POSITIONS['COL_CAR']].set_text(rs.car_name).set_color(row_color)
			if 'COL_LAPS' in COLUMN_POSITIONS:
				formatted_string = '%03d/%03d' % (rs.completed_laps, rs.number_of_laps)
				cols[COLUMN_POSITIONS['COL_LAPS']].set_text(formatted_string).set_color(row_color)
			if 'COL_COMPLETION_LAP' in COLUMN_POSITIONS:
				formatted_string = '%06.2f%%' % (rs.completion_lap)
				cols[COLUMN_POSITIONS['COL_COMPLETION_LAP']].set_text(formatted_string).set_color(row_color)
			if 'COL_COMPLETION_RACE' in COLUMN_POSITIONS:
				formatted_string = '%06.2f%%' % (rs.completion_race)
				cols[COLUMN_POSITIONS['COL_COMPLETION_RACE']].set_text(formatted_string).set_color(row_color)
			if 'COL_DIFF_LEAD' in COLUMN_POSITIONS:
				sign_lead = '+' if opponent.delta_lead is not None and opponent.delta_lead >= 0 else '-'
				delta_lead = "%s%07.3f" % (sign_lead, abs(opponent.delta_lead)) if opponent.delta_lead is not None else "+000.000"
				cols[COLUMN_POSITIONS['COL_DIFF_LEAD']].set_text(delta_lead).set_color(row_color)
			if 'COL_DIFF_PREV' in COLUMN_POSITIONS:
				sign_prev = '+' if opponent.delta_prev is not None and opponent.delta_prev >= 0 else '-'
				delta_prev = "%s%07.3f" % (sign_prev, abs(opponent.delta_prev)) if opponent.delta_prev is not None else "+000.000"
				cols[COLUMN_POSITIONS['COL_DIFF_PREV']].set_text(delta_prev).set_color(row_color)
			if 'COL_DIFF_YOU' in COLUMN_POSITIONS:
				sign_you = '+' if opponent.delta_you is not None and opponent.delta_you >= 0 else '-'
				delta_you = "%s%07.3f" % (sign_you, abs(opponent.delta_you)) if opponent.delta_you is not None else "+000.000"
				cols[COLUMN_POSITIONS['COL_DIFF_YOU']].set_text(delta_you).set_color(row_color)
			for i in range(SPLIT_COUNT):
				if 'COL_SPLIT_%d' % (i + 1) in COLUMN_POSITIONS:
					formatted_string = '%07.3f' % (rs.live_splits[i] / 1000)
					cols[COLUMN_POSITIONS['COL_SPLIT_%d' % (i + 1)]].set_text(formatted_string).set_color(row_color)
			if 'COL_CURR_LAP' in COLUMN_POSITIONS:
				cols[COLUMN_POSITIONS['COL_CURR_LAP']].set_text(time_to_string(rs.current_lap)).set_color(row_color)
			if 'COL_LAST_LAP' in COLUMN_POSITIONS:
				cols[COLUMN_POSITIONS['COL_LAST_LAP']].set_text(time_to_string(rs.last_lap)).set_color(row_color)
			if 'COL_BEST_LAP' in COLUMN_POSITIONS:
				cols[COLUMN_POSITIONS['COL_BEST_LAP']].set_text(time_to_string(rs.best_lap)).set_color(row_color)
			if 'COL_MISC' in COLUMN_POSITIONS:
				formatted_string = '%d | %05.2f' % (rs.inprogress_split, round((rs.completed_laps + rs.position), 2))
				cols[COLUMN_POSITIONS['COL_MISC']].set_text(formatted_string).set_color(row_color)

			# -------------------------------------
			#def toggle_mode(self):
			# -------------------------------------
			#self.mode_label.toggle()
			#self.ops_delta.toggle_mode(self.mode_label.current_value)

			# -------------------------------------
			#def toggle_columns(self):
			# -------------------------------------
			#self.columns_label.toggle()
			#self.settings["number_of_columns"] = self.columns_label.current_value
			#self.update_grid_visibility()

			# -------------------------------------
			#def toggle_pos_count(self):
			# -------------------------------------
			#self.pos_count_label.toggle()
			#self.settings["number_of_positions"] = self.pos_count_label.current_value
			#self.update_grid_visibility()

	# -------------------------------------
	def update_grid_visibility(self):
		# -------------------------------------
		for i in range(self.number_of_rows + HEADER_ROWS, len(self.grid.rows)):
			self.grid.hide_row(i)
		for i in range(HEADER_ROWS, self.number_of_rows + HEADER_ROWS):
			self.grid.show_row(i)
		self.set_size(self.size.x, self.grid.height + GRID_TOP_OFFSET)

		#for i in range(self.columns_label.current_value, len(self.grid.rows[0])):
		#	self.grid.hide_column(i)
		#for i in range(COLUMN_POSITIONS['COL_DIFF_LEAD'], self.columns_label.current_value):
		#for i in range(0, self.columns_label.current_value):
		#	self.grid.show_column(i)
		self.set_size(self.grid.width + BORDER + PIN_WIDTH, self.size.y)

# AC doesn't allow do bind callbacks to methods or lambdas :(
# -------------------------------------
def toggle_mode(*args):
	# -------------------------------------
	app.toggle_mode()

# -------------------------------------
#def toggle_columns(*args):
# -------------------------------------
#app.toggle_columns()

# -------------------------------------
#def toggle_pos_count(*args):
# -------------------------------------
#app.toggle_pos_count()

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
