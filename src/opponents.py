# !/usr/bin/env python
# -*- coding: utf-8 -*-

# -----------------------------------------------------------------------------
# Title       : opponents.py
# Author      : aDd1kTeD2Ka0s (add1kted2ka0s@gmail.com)
# Date        : 20-Jun-2014
# Description : Ka0s Leaderboard - Opponents Data
#             : Original code by Rombik
# -----------------------------------------------------------------------------

# -------------------------------------
# Imports
# -------------------------------------

import ac
import itertools

from collections import namedtuple
from functools import partial

from .lap_data import MultiLapData, BestLapData
from .race_status import RaceStatus
from .sim_info import info
from .utils import Signal, log

# -------------------------------------
# Globals
# -------------------------------------

counter = itertools.count()
OpponentInfo = namedtuple('OpponentInfo', 'id, grid_pos, delta_lead, delta_prev, delta_you, name')

# -------------------------------------
class OpponentsDelta(object):
	# -------------------------------------

	# -------------------------------------
	def __init__(self, best_mode=False):
		# -------------------------------------
		self.lap_datas = []
		self.race_statuses = []
		self._best_mode = best_mode
		#self.on_restart = Signal()

	# -------------------------------------
	def _init_data(self):
		# -------------------------------------
		num_cars = info.static.numCars
		lap_data_class = BestLapData if self._best_mode else MultiLapData
		self.lap_datas = [lap_data_class() for _ in range(num_cars)]
		self.race_statuses = [RaceStatus(i) for i in range(num_cars)]
		self._restart_handled = False
		for ld, rs, in zip(self.lap_datas, self.race_statuses):
			#self.on_restart.connect(ld.clear)
			#rs.on_first_line_cross.connect(ld.clear)
			rs.on_new_lap.connect(partial(ld.on_new_lap, rs))
		log('Session type %s' % info.graphics.session)
		log('Num cars %s' % num_cars)

	# -------------------------------------
	def toggle_mode(self, is_best_mode):
		# -------------------------------------
		# reinit, next on_update will fill all data
		self.__init__(is_best_mode)

	# -------------------------------------
	def get_players(self):
		# -------------------------------------
		result = {}
		for i in range(1000):
			name = ac.getDriverName(i)
			if isinstance(name, str):
				result[i] = name
		return result

	# -------------------------------------
	def reset(self):
		# -------------------------------------
		log('OpponentsDelta.reset')
		self._restart_handled = False
		for rs in self.race_statuses:
			rs.reset()
		for ld in self.lap_datas:
			ld.clear()

	# -------------------------------------
	def on_update(self, dt):
		# -------------------------------------
		# TODO or len(self.race_statuses) != info.static.numCars:
		# TODO retired car has last lap time 0?
		if not self.race_statuses:
			self._init_data()

		if info.graphics.sessionTimeLeft == float('inf'):
			if not self._restart_handled:
				self.reset()
				#self.on_restart.emit()
				self._restart_handled = True
		else:
			self._restart_handled = False

		for op, rs in enumerate(self.race_statuses):
			rs.on_update(dt)
			time = rs.current_lap if self._best_mode else rs.total_time
			self.lap_datas[op].add(rs.completed_laps, rs.position, time)

	# -------------------------------------
	def calc_deltas(self, dt, include_leader=True, limit=4):
		# -------------------------------------
		own_grid_pos, grid = self._get_grid()
		grid = self._limit_grid(own_grid_pos, grid, include_leader=include_leader, limit=limit)
		return self.calc_deltas_for_grid(dt, own_grid_pos, grid)

	# -------------------------------------
	def _get_grid(self):
		# -------------------------------------
		ordered_race_statuses = sorted(enumerate(self.race_statuses), key=_grid_sort_key_for_best_mode if self._best_mode else _grid_sort_key)
		if self._best_mode:
			ordered_race_statuses = [(i, rs) for i, rs in ordered_race_statuses if rs.best_lap]
		own_grid_pos = 0
		grid_positions = []
		for grid_pos, (car, status) in enumerate(ordered_race_statuses):
			if car == 0:
				own_grid_pos = grid_pos
			grid_positions.append((grid_pos, car, status))
		return own_grid_pos, grid_positions

	# -------------------------------------
	def _limit_grid(self, own_grid_pos, grid_positions, limit=6, include_leader=True):
		# -------------------------------------
		# TODO: brain dump, fix this mess
		if len(grid_positions) <= limit:
			return grid_positions
		half = limit // 2
		left_bound = max(own_grid_pos - half, 0)
		right_bound = min(own_grid_pos + half, len(grid_positions))
		before = grid_positions[left_bound:own_grid_pos]
		after = grid_positions[own_grid_pos:right_bound]
		total_len = len(before) + len(after)
		free = limit - total_len
		need_to_insert_leader = include_leader and own_grid_pos != 0 and left_bound != 0
		if need_to_insert_leader:
			if not free:
				if len(before) > len(after) - 1:
					before.pop(0)
				else:
					after.pop()
			else:
				free -= 1
		if free:
			if right_bound < len(grid_positions):
				after.extend(grid_positions[right_bound:right_bound + free])
			else:
				before = grid_positions[left_bound - free:left_bound] + before
		if need_to_insert_leader:
			before.insert(0, grid_positions[0])
		result = before + after
		return result

	# -------------------------------------
	def calc_deltas_for_grid(self, dt, own_grid_pos, grid):
		# -------------------------------------
		# Calculate metadata for YOU
		id_you = 0
		grid_pos_you = own_grid_pos
		status_you = self.race_statuses[id_you]
		lap_data_you = self.lap_datas[id_you]
		laps_you, position_you = status_you.completed_laps, status_you.position
		time_you = status_you.current_lap if self._best_mode else status_you.total_time

		# Calculate metadata for LEAD
		id_lead = grid[0][1]
		grid_pos_lead = 0
		status_lead = self.race_statuses[id_lead]
		lap_data_lead = self.lap_datas[id_lead]
		laps_lead, position_lead = status_lead.completed_laps, status_lead.position
		time_lead = status_lead.current_lap if self._best_mode else status_lead.total_time

		opponents_info = []

		for grid_pos, op, rs in grid:
			# Calculate metadata for PREV
			if grid_pos > 0:
				id_prev = grid[grid_pos - 1][1]
				grid_pos_prev = grid_pos - 1
			else:
				id_prev = id_lead
				grid_pos_prev = grid_pos_lead
			status_prev = self.race_statuses[id_prev]
			lap_data_prev = self.lap_datas[id_prev]
			laps_prev, position_prev = status_prev.completed_laps, status_prev.position
			time_prev = status_prev.current_lap if self._best_mode else status_prev.total_time

			if self._best_mode:
				time_delta_lead = self.lap_datas[op].best_time_at_position(position_lead)
				time_delta_prev = self.lap_datas[op].best_time_at_position(position_prev)
				time_delta_you = self.lap_datas[op].best_time_at_position(position_you)
				sign_lead = sign_prev = sign_you = 1
			else:
				# Calculate time_delta for LEAD
				if grid_pos > grid_pos_lead:
					time_delta_lead = lap_data_lead.time_at_position(rs.completed_laps, rs.position)
					sign_lead = 1
				else:
					time_delta_lead = self.lap_datas[op].time_at_position(laps_lead, position_lead)
					sign_lead = -1
				# Calculate time_delta for PREV
				if grid_pos > grid_pos_prev:
					time_delta_prev = lap_data_prev.time_at_position(rs.completed_laps, rs.position)
					sign_prev = 1
				else:
					time_delta_prev = self.lap_datas[op].time_at_position(laps_prev, position_prev)
					sign_prev = -1
				# Calculate time_delta for YOU
				if grid_pos > grid_pos_you:
					time_delta_you = lap_data_you.time_at_position(rs.completed_laps, rs.position)
					sign_you = 1
				else:
					time_delta_you = self.lap_datas[op].time_at_position(laps_you, position_you)
					sign_you = -1
			# Calculate delta for LEAD
			if time_delta_lead is None:
				delta_lead = None
			else:
				delta_lead = (time_lead - time_delta_lead) / 1000.0 * sign_lead
			# Calculate delta for PREV
			if time_delta_prev is None:
				delta_prev = None
			else:
				delta_prev = (time_prev - time_delta_prev) / 1000.0 * sign_prev
			# Calculate delta for YOU
			if time_delta_you is None:
				delta_you = None
			else:
				delta_you = (time_you - time_delta_you) / 1000.0 * sign_you

			opponents_info.append(OpponentInfo(op, grid_pos, delta_lead, delta_prev, delta_you, rs.driver_name))

		return opponents_info

# -------------------------------------
def _grid_sort_key(e):
	# -------------------------------------
	rs = e[1]
	return -rs.completion_race

# -------------------------------------
def _grid_sort_key_for_best_mode(e):
	# -------------------------------------
	rs = e[1]
	return rs.best_lap
