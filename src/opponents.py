#!/usr/bin/env python
# -*- coding: utf-8 -*-

# -----------------------------------------------------------------------------
# Title       : application.py
# Author      : aDd1kTeD2Ka0s (add1kted2ka0s@gmail.com)
# Date        : 20-Jun-2014
# Description : Ka0s Leaderboard - Opponents Data
# -----------------------------------------------------------------------------

# -------------------------------------
# Imports
# -------------------------------------

from collections import namedtuple
from functools import partial

from .lap_data import MultiLapData, BestLapData
from .utils import log
from .race_status import RaceStatus
from .sim_info import info
from .delta_roc import DeltaROCAggregator
import itertools

# -------------------------------------
# Globals
# -------------------------------------

counter = itertools.count()
OpponentInfo = namedtuple("OpponentInfo", "id, grid_pos, delta, name, roc")

# -------------------------------------
class OpponentsDelta(object):
# -------------------------------------
	# -------------------------------------
	def __init__(self, best_mode=False, delta_roc_period=30):
	# -------------------------------------
		self.lap_datas = []
		self.race_statuses = []
		self.deltas_roc = []
		self._delta_roc_period = delta_roc_period
		self._best_mode = best_mode

	# -------------------------------------
	def _init_data(self):
	# -------------------------------------
		log("Session type %s" % info.graphics.session)
		num_cars = info.static.numCars
		log("Num cars %s" % num_cars)
		lap_data_class = BestLapData if self._best_mode else MultiLapData
		self.lap_datas = [lap_data_class() for _ in range(num_cars)]
		self.race_statuses = [RaceStatus(i) for i in range(num_cars)]
		self.deltas_roc = [DeltaROCAggregator(self._delta_roc_period) for _ in range(num_cars)]
		for ld, rs, dr in zip(self.lap_datas, self.race_statuses, self.deltas_roc):
			rs.on_restart.connect(ld.clear)
			rs.on_first_line_cross.connect(ld.clear)
			rs.on_restart.connect(dr.clear)
			rs.on_new_lap.connect(partial(ld.on_new_lap, rs))

	# -------------------------------------
	def toggle_mode(self, is_best_mode):
	# -------------------------------------
		# reinit, next on_update will fill all data
		self.__init__(is_best_mode, self._delta_roc_period)

	# -------------------------------------
	def get_players(self):
	# -------------------------------------
		import ac

		result = {}
		for i in range(1000):
			name = ac.getDriverName(i)
			if isinstance(name, str):
				result[i] = name
		return result

	# -------------------------------------
	def on_update(self, dt):
	# -------------------------------------
		# TODO or len(self.race_statuses) != info.static.numCars:
		# TODO retired car has last lap time 0?
		if not self.race_statuses:
			self._init_data()
			#
		# if not next(counter) % 30:
		# log(str(self.get_players()))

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
		own_status = self.race_statuses[0]
		own_lap_data = self.lap_datas[0]
		own_laps, own_position = own_status.completed_laps, own_status.position
		own_time = own_status.current_lap if self._best_mode else own_status.total_time
		opponents_info = []

		for grid_pos, op, rs in grid:
			if self._best_mode:
				time = self.lap_datas[op].best_time_at_position(own_position)
				sign = 1
			else:
				if grid_pos > own_grid_pos:
					time = own_lap_data.time_at_position(rs.completed_laps, rs.position)
					sign = 1
				else:
					time = self.lap_datas[op].time_at_position(own_laps, own_position)
					sign = -1
			if time is None:
				delta = None
				roc = 0.0
			else:
				delta = (own_time - time) / 1000.0 * sign
				roc = self.deltas_roc[op].update(-delta if not self._best_mode else delta, dt)
				# ---KA0S---EDIT---START---#
			opponents_info.append(OpponentInfo(op, grid_pos, delta, rs.driver_name, roc))
			#opponents_info.append(OpponentInfo(op, grid_pos, delta, rs.car_name, roc))
			#---KA0S---EDIT---END---#
		return opponents_info

# -------------------------------------
def _grid_sort_key(e):
# -------------------------------------
	rs = e[1]
	return -rs.completed_laps, -rs.position

# -------------------------------------
def _grid_sort_key_for_best_mode(e):
# -------------------------------------
	rs = e[1]
	return rs.best_lap
