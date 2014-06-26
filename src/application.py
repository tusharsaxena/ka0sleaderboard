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
import time

from .config import *
from .gui.widgets import Control, Grid, time_to_string
from .cars import Cars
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
		self.last_timestamp = 0
		self.number_of_rows = DEFAULT_NUMBER_OF_ROWS
		self._save_dir = os.path.join(os.path.expanduser('~'), '.AssettoCorsaKa0sLeaderboard')
		self.settings = Settings(os.path.join(self._save_dir, 'settings.json'), DEFAULT_SETTINGS, auto_save=True)
		self.cars = Cars()

	# -------------------------------------
	def on_startup(self, ac_version):
		# -------------------------------------
		# Initialize grid
		self.set_size(MAX_WIDTH, MAX_HEIGHT).hide_icon().hide_title().set_bg_opacity(WINDOW_OPACITY).set_border(0)
		self.grid = Grid(N_LABELS, len(COLUMN_WIDTHS), ROW_HEIGHT, COLUMN_WIDTHS, font_size=FONT_SIZE, x=WINDOW_BORDER, y=WINDOW_BORDER + WINDOW_TOP_OFFSET)

		# Load Settings
		#self.pos_count_label.current_value = self.settings['number_of_positions']
		#self.columns_label.current_value = self.settings['number_of_columns']

		# Set column labels
		self.grid.set_texts(*((0,) + COLUMN_LABELS))

		# Set alignment for every column
		for row in self.grid.rows:
			for column_id, column in enumerate(COLUMN_LABELS):
				alignment = COLUMN_ALIGNS[column_id]
				row[column_id].align(alignment)

		# Set header color
		for row in self.grid.rows[:HEADER_ROWS]:
			for column_id, column in enumerate(COLUMN_LABELS):
				row[column_id].set_bg_color(COLOR_BACKGROUND_HEADER).set_bg_opacity(OPACITY_BACKGROUND_HEADER)

		# Update grid
		self.update_grid_visibility()

		return NAME

	# -------------------------------------
	def on_update(self, dt):
		# -------------------------------------
		# Refresh display only every UPDATE_FREQUENCY milliseconds
		current_timestamp = time.time()
		if (current_timestamp - self.last_timestamp) < UPDATE_FREQUENCY:
			return
		self.last_timestamp = current_timestamp

		self.refresh_opacity()
		self.cars.on_update(dt, include_leader=True, limit=self.number_of_rows)

		visible_cars_deltas = self.cars.calc_deltas()
		best_worst = self.cars.calc_best_worst()

		for grid_row_id, cols in enumerate(self.grid.rows[HEADER_ROWS:]):

			if grid_row_id >= len(self.cars.visible_grid):
				self.grid.clear_row(grid_row_id + HEADER_ROWS)
				continue

			(grid_pos, car_id) = self.cars.visible_grid[grid_row_id]
			car_delta = visible_cars_deltas[grid_row_id]
			car_state = self.cars.car_states[car_id]

			if grid_row_id % 2 == 0:
				color_foreground = COLOR_FOREGROUND_ROW_1
				color_background = COLOR_BACKGROUND_ROW_1
				opacity_background = OPACITY_BACKGROUND_ROW_1
			else:
				color_foreground = COLOR_FOREGROUND_ROW_2
				color_background = COLOR_BACKGROUND_ROW_2
				opacity_background = OPACITY_BACKGROUND_ROW_2

			if car_id == 0 and ENABLE_SELF_COLOR:
				if COLOR_FOREGROUND_SELF:
					color_foreground = COLOR_FOREGROUND_SELF
				if COLOR_BACKGROUND_SELF:
					color_background = COLOR_BACKGROUND_SELF
				if OPACITY_BACKGROUND_SELF:
					opacity_background = OPACITY_BACKGROUND_SELF
			else:

			# Set label texts
			# --- COL_POSITION ---
			if 'COL_POSITION' in COLUMN_POSITIONS:
				formatted_string = '%-2d' % (grid_pos + 1)
				cols[COLUMN_POSITIONS['COL_POSITION']].set_text(formatted_string).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_NAME ---
			if 'COL_NAME' in COLUMN_POSITIONS:
				trimmed_column = self.trim_column('COL_NAME', car_state.driver_name, 2)
				cols[COLUMN_POSITIONS['COL_NAME']].set_text(trimmed_column).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_CAR ---
			if 'COL_CAR' in COLUMN_POSITIONS:
				trimmed_column = self.trim_column('COL_CAR', car_state.car_name)
				cols[COLUMN_POSITIONS['COL_CAR']].set_text(trimmed_column).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_LAPS ---
			if 'COL_LAPS' in COLUMN_POSITIONS:
				formatted_string = '%d/%d' % (car_state.completed_laps, car_state.number_of_laps)
				cols[COLUMN_POSITIONS['COL_LAPS']].set_text(formatted_string).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_COMPLETION_LAP ---
			if 'COL_COMPLETION_LAP' in COLUMN_POSITIONS:
				formatted_string = '%.2f%%' % (car_state.completion_lap)
				cols[COLUMN_POSITIONS['COL_COMPLETION_LAP']].set_text(formatted_string).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_COMPLETION_RACE ---
			if 'COL_COMPLETION_RACE' in COLUMN_POSITIONS:
				formatted_string = '%.2f%%' % (car_state.completion_race)
				cols[COLUMN_POSITIONS['COL_COMPLETION_RACE']].set_text(formatted_string).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_DISTANCE_LAP ---
			if 'COL_DISTANCE_LAP' in COLUMN_POSITIONS:
				if SPEED_UNIT == SPEED_UNIT_KMH:
					formatted_string = '%.3f %s' % (car_state.distance_lap_km, SPEED_UNIT['distance_suffix_large'])
				elif SPEED_UNIT == SPEED_UNIT_MPH:
					formatted_string = '%.2f %s' % (car_state.distance_lap_mi, SPEED_UNIT['distance_suffix_large'])
				cols[COLUMN_POSITIONS['COL_DISTANCE_LAP']].set_text(formatted_string).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_DISTANCE_RACE ---
			if 'COL_DISTANCE_RACE' in COLUMN_POSITIONS:
				if SPEED_UNIT == SPEED_UNIT_KMH:
					formatted_string = '%.3f %s' % (car_state.distance_race_km, SPEED_UNIT['distance_suffix_large'])
				elif SPEED_UNIT == SPEED_UNIT_MPH:
					formatted_string = '%.2f %s' % (car_state.distance_race_mi, SPEED_UNIT['distance_suffix_large'])
				cols[COLUMN_POSITIONS['COL_DISTANCE_RACE']].set_text(formatted_string).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_DIFF_TIME_LEAD ---
			if 'COL_DIFF_TIME_LEAD' in COLUMN_POSITIONS:
				sign_time_lead = '+' if car_delta.delta_time_lead is not None and car_delta.delta_time_lead >= 0 else '-'
				delta_time_lead = '%s%.3fs' % (sign_time_lead, abs(car_delta.delta_time_lead)) if car_delta.delta_time_lead is not None else '+0.000'
				cols[COLUMN_POSITIONS['COL_DIFF_TIME_LEAD']].set_text(delta_time_lead).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_DIFF_TIME_PREV ---
			if 'COL_DIFF_TIME_PREV' in COLUMN_POSITIONS:
				sign_time_prev = '+' if car_delta.delta_time_prev is not None and car_delta.delta_time_prev >= 0 else '-'
				delta_time_prev = '%s%.3fs' % (sign_time_prev, abs(car_delta.delta_time_prev)) if car_delta.delta_time_prev is not None else '+0.000'
				cols[COLUMN_POSITIONS['COL_DIFF_TIME_PREV']].set_text(delta_time_prev).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_DIFF_TIME_YOU ---
			if 'COL_DIFF_TIME_YOU' in COLUMN_POSITIONS:
				sign_time_you = '+' if car_delta.delta_time_you is not None and car_delta.delta_time_you >= 0 else '-'
				delta_time_you = '%s%.3fs' % (sign_time_you, abs(car_delta.delta_time_you)) if car_delta.delta_time_you is not None else '+0.000'
				cols[COLUMN_POSITIONS['COL_DIFF_TIME_YOU']].set_text(delta_time_you).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_DIFF_DISTANCE_LEAD ---
			if 'COL_DIFF_DISTANCE_LEAD' in COLUMN_POSITIONS:
				if SPEED_UNIT == SPEED_UNIT_KMH:
					sign_distance_lead = '+' if car_delta.delta_distance_lead_km is not None and car_delta.delta_distance_lead_km >= 0 else '-'
					delta_distance_lead = '%s%.3f %s' % (sign_distance_lead, abs(car_delta.delta_distance_lead_km), SPEED_UNIT['distance_suffix_large']) if car_delta.delta_distance_lead_km is not None else '+0.000'
				elif SPEED_UNIT == SPEED_UNIT_MPH:
					sign_distance_lead = '+' if car_delta.delta_distance_lead_mi is not None and car_delta.delta_distance_lead_mi >= 0 else '-'
					delta_distance_lead = '%s%.3f %s' % (sign_distance_lead, abs(car_delta.delta_distance_lead_mi), SPEED_UNIT['distance_suffix_large']) if car_delta.delta_distance_lead_mi is not None else '+0.000'
				cols[COLUMN_POSITIONS['COL_DIFF_DISTANCE_LEAD']].set_text(delta_distance_lead).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_DIFF_DISTANCE_PREV ---
			if 'COL_DIFF_DISTANCE_PREV' in COLUMN_POSITIONS:
				if SPEED_UNIT == SPEED_UNIT_KMH:
					sign_distance_prev = '+' if car_delta.delta_distance_prev_km is not None and car_delta.delta_distance_prev_km >= 0 else '-'
					delta_distance_prev = '%s%.3f %s' % (sign_distance_prev, abs(car_delta.delta_distance_prev_km), SPEED_UNIT['distance_suffix_large']) if car_delta.delta_distance_prev_km is not None else '+0.000'
				elif SPEED_UNIT == SPEED_UNIT_MPH:
					sign_distance_prev = '+' if car_delta.delta_distance_prev_mi is not None and car_delta.delta_distance_prev_mi >= 0 else '-'
					delta_distance_prev = '%s%.3f %s' % (sign_distance_prev, abs(car_delta.delta_distance_prev_mi), SPEED_UNIT['distance_suffix_large']) if car_delta.delta_distance_prev_mi is not None else '+0.000'
				cols[COLUMN_POSITIONS['COL_DIFF_DISTANCE_PREV']].set_text(delta_distance_prev).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_DIFF_DISTANCE_YOU ---
			if 'COL_DIFF_DISTANCE_YOU' in COLUMN_POSITIONS:
				if SPEED_UNIT == SPEED_UNIT_KMH:
					sign_distance_you = '+' if car_delta.delta_distance_you_km is not None and car_delta.delta_distance_you_km >= 0 else '-'
					delta_distance_you = '%s%.3f %s' % (sign_distance_you, abs(car_delta.delta_distance_you_km), SPEED_UNIT['distance_suffix_large']) if car_delta.delta_distance_you_km is not None else '+0.000'
				elif SPEED_UNIT == SPEED_UNIT_MPH:
					sign_distance_you = '+' if car_delta.delta_distance_you_mi is not None and car_delta.delta_distance_you_mi >= 0 else '-'
					delta_distance_you = '%s%.3f %s' % (sign_distance_you, abs(car_delta.delta_distance_you_mi), SPEED_UNIT['distance_suffix_large']) if car_delta.delta_distance_you_mi is not None else '+0.000'
				cols[COLUMN_POSITIONS['COL_DIFF_DISTANCE_YOU']].set_text(delta_distance_you).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_SPLIT ---
			for split_index in range(SPLIT_COUNT):
				if 'COL_SPLIT_%d' % (split_index + 1) in COLUMN_POSITIONS:
					formatted_string = '%.3f' % (car_state.live_splits[split_index] / 1000)
					cols[COLUMN_POSITIONS['COL_SPLIT_%d' % (split_index + 1)]].set_text(formatted_string).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
					if ENABLE_BEST_WORST_COLOR:
						if best_worst['splits']['best'][split_index]['car_id'] == car_id:
							self.update_column_best_worst(cols[COLUMN_POSITIONS['COL_SPLIT_%d' % (split_index + 1)]], COLOR_BEST)
						elif best_worst['splits']['worst'][split_index]['car_id'] == car_id:
							self.update_column_best_worst(cols[COLUMN_POSITIONS['COL_SPLIT_%d' % (split_index + 1)]], COLOR_WORST)
			# --- COL_CURR_LAP ---
			if 'COL_CURR_LAP' in COLUMN_POSITIONS:
				cols[COLUMN_POSITIONS['COL_CURR_LAP']].set_text(time_to_string(car_state.current_lap)).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_LAST_LAP ---
			if 'COL_LAST_LAP' in COLUMN_POSITIONS:
				cols[COLUMN_POSITIONS['COL_LAST_LAP']].set_text(time_to_string(car_state.last_lap)).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
				if ENABLE_BEST_WORST_COLOR:
					if best_worst['last_lap']['best']['car_id'] == car_id:
						self.update_column_best_worst(cols[COLUMN_POSITIONS['COL_LAST_LAP']], COLOR_BEST)
					elif best_worst['last_lap']['worst']['car_id'] == car_id:
						self.update_column_best_worst(cols[COLUMN_POSITIONS['COL_LAST_LAP']], COLOR_WORST)
			# --- COL_BEST_LAP ---
			if 'COL_BEST_LAP' in COLUMN_POSITIONS:
				cols[COLUMN_POSITIONS['COL_BEST_LAP']].set_text(time_to_string(car_state.best_lap)).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
				if ENABLE_BEST_WORST_COLOR:
					if best_worst['best_lap']['best']['car_id'] == car_id:
						self.update_column_best_worst(cols[COLUMN_POSITIONS['COL_BEST_LAP']], COLOR_BEST)
					elif best_worst['best_lap']['worst']['car_id'] == car_id:
						self.update_column_best_worst(cols[COLUMN_POSITIONS['COL_BEST_LAP']], COLOR_WORST)
			# --- COL_SPEED_CURRENT ---
			if 'COL_SPEED_CURRENT' in COLUMN_POSITIONS:
				if SPEED_UNIT == SPEED_UNIT_KMH:
					formatted_string = '%d %s' % (car_state.speed_kmh_current, SPEED_UNIT['speed_suffix'])
				elif SPEED_UNIT == SPEED_UNIT_MPH:
					formatted_string = '%d %s' % (car_state.speed_mph_current, SPEED_UNIT['speed_suffix'])
				cols[COLUMN_POSITIONS['COL_SPEED_CURRENT']].set_text(formatted_string).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
			# --- COL_SPEED_MAX ---
			if 'COL_SPEED_MAX' in COLUMN_POSITIONS:
				if SPEED_UNIT == SPEED_UNIT_KMH:
					formatted_string = '%.2f %s' % (car_state.speed_kmh_max, SPEED_UNIT['speed_suffix'])
				elif SPEED_UNIT == SPEED_UNIT_MPH:
					formatted_string = '%.2f %s' % (car_state.speed_mph_max, SPEED_UNIT['speed_suffix'])
				cols[COLUMN_POSITIONS['COL_SPEED_MAX']].set_text(formatted_string).set_color(color_foreground).set_bg_color(color_background).set_bg_opacity(opacity_background)
				if ENABLE_BEST_WORST_COLOR:
					if best_worst['speed_max']['best']['car_id'] == car_id:
						self.update_column_best_worst(cols[COLUMN_POSITIONS['COL_SPEED_MAX']], COLOR_BEST)
					elif best_worst['speed_max']['worst']['car_id'] == car_id:
						self.update_column_best_worst(cols[COLUMN_POSITIONS['COL_SPEED_MAX']], COLOR_WORST)

	# -------------------------------------
	def trim_column(self, col_name, value, extra_time=0):
		# -------------------------------------
		return value[:COL_SETTINGS[col_name]['width'] - extra_time]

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
		for i in range(self.number_of_rows + HEADER_ROWS, len(self.grid.rows)):
			self.grid.hide_row(i)
		for i in range(HEADER_ROWS, self.number_of_rows + HEADER_ROWS):
			self.grid.show_row(i)
		self.set_size(self.size.x, self.grid.height + GRID_TOP_OFFSET)
		self.set_size(self.grid.width + WINDOW_BORDER + WINDOW_PIN_WIDTH, self.size.y)

# -------------------------------------
def time_left_as_string():
	# -------------------------------------
	try:
		return time_to_string(int(info.graphics.sessionTimeLeft), include_ms=False)
	except OverflowError:
		return 'inf'

# -------------------------------------
# Main
# -------------------------------------
app = Ka0sLeaderboardApp()
