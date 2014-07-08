# !/usr/bin/env python
# -*- coding: utf-8 -*-

# -----------------------------------------------------------------------------
# Title       : applaps.py
# Author      : aDd1kTeD2Ka0s (add1kted2ka0s@gmail.com)
# Date        : 20-Jun-2014
# Description : Ka0s Leaderboard - AC application - Laps
#             : Original code by Rombik
# -----------------------------------------------------------------------------

# -------------------------------------
# Imports
# -------------------------------------

import ac
import time

from .config import *
from ..lib.widgets import Control, Grid, Label, time_to_string
from .appdata import app_data
from ..lib.sim_info import info
from ..lib.utils import log

# -------------------------------------
class AppLaps(Control):
	# -------------------------------------

	NAME = 'Ka0s Laps'

	# -------------------------------------
	def __init__(self):
		# -------------------------------------
		self.app_id = ac.newApp(self.NAME)
		super().__init__(self.app_id)
		self.last_timestamp = 0
		self.selected_driver = None

	# -------------------------------------
	def on_startup(self, ac_version):
		# -------------------------------------
		# Initialize window
		self.set_size(MAX_WIDTH_APP_LAPS, MAX_HEIGHT_APP_LAPS).hide_icon().hide_title().set_bg_opacity(WINDOW_OPACITY).set_border(0)

		# Initialize grid
		self.grid = Grid(N_LABELS_APP_LAPS, len(COLUMN_WIDTHS_APP_LAPS), ROW_HEIGHT, COLUMN_WIDTHS_APP_LAPS, font_size=FONT_SIZE, x=WINDOW_BORDER, y=WINDOW_BORDER + WINDOW_TOP_OFFSET + TOP_OFFSET_APP_LAPS, app_id=self.app_id)

		# Set column labels
		self.grid.set_texts(*((0,) + COLUMN_LABELS_APP_LAPS))

		# Set alignment for every column
		for row in self.grid.rows:
			for column_id, column in enumerate(COLUMN_LABELS_APP_LAPS):
				alignment = COLUMN_ALIGNS_APP_LAPS[column_id]
				row[column_id].align(alignment)

		# Set header color
		for row in self.grid.rows[:HEADER_ROWS_APP_LAPS]:
			for column_id, column in enumerate(COLUMN_LABELS_APP_LAPS):
				row[column_id].set_bg_color(COLOR_BACKGROUND_HEADER).set_bg_opacity(OPACITY_BACKGROUND_HEADER)

		# Driver selection label
		self.driver_selection_label = Label(text='Driver Name', app_id=self.app_id)
		self.driver_selection_label.set_pos(WINDOW_BORDER + LEFT_RIGHT_LABEL_WIDTH_APP_LAPS, WINDOW_BORDER)
		self.driver_selection_label.set_size(sum(COLUMN_WIDTHS_APP_LAPS) - LEFT_RIGHT_LABEL_WIDTH_APP_LAPS * 2, TOP_OFFSET_APP_LAPS)
		self.driver_selection_label.set_font_size(FONT_SIZE).align('center')
		self.driver_selection_label.set_color(COLOR_FOREGROUND_HEADER_LABEL).set_bg_color(COLOR_BACKGROUND_HEADER_LABEL).set_bg_opacity(OPACITY_BACKGROUND_HEADER_LABEL)

		# Driver selection left label
		self.driver_selection_left_label = Label(text='<', app_id=self.app_id)
		self.driver_selection_left_label.set_pos(WINDOW_BORDER, WINDOW_BORDER)
		self.driver_selection_left_label.set_size(LEFT_RIGHT_LABEL_WIDTH_APP_LAPS, TOP_OFFSET_APP_LAPS)
		self.driver_selection_left_label.set_font_size(FONT_SIZE).align('center')
		self.driver_selection_left_label.set_color(COLOR_FOREGROUND_HEADER_LEFT_RIGHT_LABEL).set_bg_color(COLOR_BACKGROUND_HEADER_LEFT_RIGHT_LABEL).set_bg_opacity(OPACITY_BACKGROUND_HEADER_LEFT_RIGHT_LABEL)
		self.driver_selection_left_label.add_click_listener(driver_selection_left_label_on_clicked)

		# Driver selection right label
		self.driver_selection_right_label = Label(text='>', app_id=self.app_id)
		self.driver_selection_right_label.set_pos(WINDOW_BORDER + sum(COLUMN_WIDTHS_APP_LAPS) - LEFT_RIGHT_LABEL_WIDTH_APP_LAPS, WINDOW_BORDER)
		self.driver_selection_right_label.set_size(LEFT_RIGHT_LABEL_WIDTH_APP_LAPS, TOP_OFFSET_APP_LAPS)
		self.driver_selection_right_label.set_font_size(FONT_SIZE).align('center')
		self.driver_selection_right_label.set_color(COLOR_FOREGROUND_HEADER_LEFT_RIGHT_LABEL).set_bg_color(COLOR_BACKGROUND_HEADER_LEFT_RIGHT_LABEL).set_bg_opacity(OPACITY_BACKGROUND_HEADER_LEFT_RIGHT_LABEL)
		self.driver_selection_right_label.add_click_listener(driver_selection_right_label_on_clicked)

		self.selected_driver = 0
		self.driver_selection_label.set_text(ac.getDriverName(self.selected_driver))

		# Update grid
		self.update_grid_visibility()

		return self.NAME

	# -------------------------------------
	def on_update(self, dt):
		# -------------------------------------
		# Refresh display only every UPDATE_FREQUENCY milliseconds
		current_timestamp = time.time()
		if (current_timestamp - self.last_timestamp) < UPDATE_FREQUENCY:
			return
		self.last_timestamp = current_timestamp

		self.refresh_opacity()

		for grid_row_id, cols in enumerate(self.grid.rows[HEADER_ROWS:]):
			car_id = self.selected_driver
			car_state = app_data.cars.car_states[car_id]
			lap_num = car_state.completed_laps - grid_row_id + 1

			if grid_row_id >= car_state.completed_laps + 1:
				self.grid.clear_row(grid_row_id + HEADER_ROWS)
				continue

			if grid_row_id % 2 == 0:
				color_foreground = COLOR_FOREGROUND_ROW_1
				color_background = COLOR_BACKGROUND_ROW_1
				opacity_background = OPACITY_BACKGROUND_ROW_1
			else:
				color_foreground = COLOR_FOREGROUND_ROW_2
				color_background = COLOR_BACKGROUND_ROW_2
				opacity_background = OPACITY_BACKGROUND_ROW_2

			# Set label texts
			# --- COL_LAP_NUM ---
			if 'COL_LAP_NUM' in COLUMN_POSITIONS_APP_LAPS:
				formatted_string = '%-2d' % (lap_num)
				cols[COLUMN_POSITIONS_APP_LAPS['COL_LAP_NUM']].set_text(formatted_string).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_SPLIT ---
			for split_index in range(SPLIT_COUNT):
				if 'COL_SPLIT_%d' % (split_index + 1) in COLUMN_POSITIONS_APP_LAPS:
					formatted_string = '%.3f' % (car_state.splits[lap_num][split_index] / 1000)
					cols[COLUMN_POSITIONS_APP_LAPS['COL_SPLIT_%d' % (split_index + 1)]].set_text(formatted_string).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
					"""
					if ENABLE_BEST_WORST_COLOR:
						if app_data.best_worst['splits']['best'][split_index]['car_id'] == car_id:
							self.update_column_best_worst(cols[COLUMN_POSITIONS_APP_LAPS['COL_SPLIT_%d' % (split_index + 1)]], COLOR_BEST)
						elif app_data.best_worst['splits']['worst'][split_index]['car_id'] == car_id:
							self.update_column_best_worst(cols[COLUMN_POSITIONS_APP_LAPS['COL_SPLIT_%d' % (split_index + 1)]], COLOR_WORST)
					"""
			# --- COL_LAP_TIME ---
			if 'COL_LAP_TIME' in COLUMN_POSITIONS_APP_LAPS:
				cols[COLUMN_POSITIONS_APP_LAPS['COL_LAP_TIME']].set_text(time_to_string(car_state.laps[lap_num])).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
				"""
				if ENABLE_BEST_WORST_COLOR:
					if app_data.best_worst['last_lap']['best']['car_id'] == car_id:
						self.update_column_best_worst(cols[COLUMN_POSITIONS_APP_LAPS['COL_LAST_LAP']], COLOR_BEST)
					elif app_data.best_worst['last_lap']['worst']['car_id'] == car_id:
						self.update_column_best_worst(cols[COLUMN_POSITIONS_APP_LAPS['COL_LAST_LAP']], COLOR_WORST)
				"""

	# -------------------------------------
	def trim_column(self, col_name, value, extra_time=0):
		# -------------------------------------
		return value[:COL_SETTINGS_LAPS[col_name]['width'] - extra_time]

	# -------------------------------------
	def update_column_best_worst(self, column, color_dict):
		# -------------------------------------
		if COLOR_FOREGROUND_BEST:
			column.set_color(color_dict['foreground'])
		if COLOR_BACKGROUND_BEST:
			column.set_bg_color(color_dict['background'])
		if OPACITY_BACKGROUND_BEST:
			column.set_bg_opacity(color_dict['opacity'])

	# -------------------------------------
	def update_grid_visibility(self):
		# -------------------------------------
		for i in range(HEADER_ROWS_APP_LAPS + NUMBER_OF_ROWS_APP_LAPS, len(self.grid.rows)):
			self.grid.hide_row(i)
		for i in range(HEADER_ROWS_APP_LAPS, HEADER_ROWS_APP_LAPS + NUMBER_OF_ROWS_APP_LAPS):
			self.grid.show_row(i)
		self.set_size(self.size.x, self.grid.height + GRID_TOP_OFFSET + TOP_OFFSET_APP_LAPS)
		self.set_size(self.grid.width + WINDOW_BORDER + WINDOW_PIN_WIDTH, self.size.y)

	# -------------------------------------
	def driver_selection_left_label_on_clicked(self):
		# -------------------------------------
		if self.selected_driver is None:
			car_id = 0
		else:
			index = app_data.cars.cars_list.index(self.selected_driver)
			if index == app_data.cars.cars_id_min:
				car_id = app_data.cars.cars_id_max
			else:
				car_id = app_data.cars.cars_list[index - 1]
		self.selected_driver = car_id
		self.driver_selection_label.set_text(app_data.cars.cars_dict[car_id]['driver_name'])

	# -------------------------------------
	def driver_selection_right_label_on_clicked(self):
		# -------------------------------------
		if self.selected_driver is None:
			car_id = 0
		else:
			index = app_data.cars.cars_list.index(self.selected_driver)
			if index == app_data.cars.cars_id_max:
				car_id = app_data.cars.cars_id_min
			else:
				car_id = app_data.cars.cars_list[index + 1]
		self.selected_driver = car_id
		self.driver_selection_label.set_text(app_data.cars.cars_dict[car_id]['driver_name'])

# -------------------------------------
def time_left_as_string():
	# -------------------------------------
	try:
		return time_to_string(int(info.graphics.sessionTimeLeft), include_ms=False)
	except OverflowError:
		return 'inf'

# -------------------------------------
def driver_selection_left_label_on_clicked(*args):
	# -------------------------------------
	app_laps.driver_selection_left_label_on_clicked()

# -------------------------------------
def driver_selection_right_label_on_clicked(*args):
	# -------------------------------------
	app_laps.driver_selection_right_label_on_clicked()

# -------------------------------------
# Main
# -------------------------------------
app_laps = AppLaps()
