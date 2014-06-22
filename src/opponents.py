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

from .lap_data import MultiLapData
from .race_status import RaceStatus
from .sim_info import info

# -------------------------------------
# Globals
# -------------------------------------

counter = itertools.count()
OpponentInfo = namedtuple('OpponentInfo', 'id, grid_pos, delta_lead, delta_prev, delta_you, name')

# -------------------------------------
class OpponentsDelta(object):
	# -------------------------------------

	# -------------------------------------
	def __init__(self):
		# -------------------------------------
		self.lap_datas = []
		self.race_statuses = []

	# -------------------------------------
	def _init_data(self):
		# -------------------------------------
		num_cars = info.static.numCars
		lap_data_class = MultiLapData
		self.lap_datas = [lap_data_class() for _ in range(num_cars)]
		self.race_statuses = [RaceStatus(i) for i in range(num_cars)]
		self._restart_handled = False
		for ld, rs, in zip(self.lap_datas, self.race_statuses):
			rs.on_new_lap.connect(partial(ld.on_new_lap, rs))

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
				self._restart_handled = True
		else:
			self._restart_handled = False

		for op, rs in enumerate(self.race_statuses):
			rs.on_update(dt)
			time = rs.total_time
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
		ordered_race_statuses = sorted(enumerate(self.race_statuses), key=_grid_sort_key)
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
		entry = dict()

		# Calculate metadata for YOU
		id_you = 0
		grid_pos_you = own_grid_pos
		self.calc_deltas_for_grid_build_entry(entry, 'YOU', id_you, grid_pos_you)

		# Calculate metadata for LEAD
		id_lead = grid[0][1]
		grid_pos_lead = 0
		self.calc_deltas_for_grid_build_entry(entry, 'LEAD', id_lead, grid_pos_lead)

		opponents_info = []

		for grid_pos, op, rs in grid:
			# Calculate metadata for PREV
			if grid_pos > 0:
				id_prev = grid[grid_pos - 1][1]
				grid_pos_prev = grid_pos - 1
			else:
				id_prev = id_lead
				grid_pos_prev = grid_pos_lead
			self.calc_deltas_for_grid_build_entry(entry, 'PREV', id_prev, grid_pos_prev)

			# Calculate deltas
			delta_lead = self.calc_deltas_for_grid_calculation(op, rs, grid_pos, entry['LEAD'])
			delta_prev = self.calc_deltas_for_grid_calculation(op, rs, grid_pos, entry['PREV'])
			delta_you = self.calc_deltas_for_grid_calculation(op, rs, grid_pos, entry['YOU'])

			# Build opponents_info object
			opponents_info.append(OpponentInfo(op, grid_pos, delta_lead, delta_prev, delta_you, rs.driver_name))

		return opponents_info

	# -------------------------------------
	def calc_deltas_for_grid_build_entry(self, entry, mode, id, grid_pos):
		# -------------------------------------
		entry[mode] = dict()
		entry[mode]['grid_pos'] = grid_pos
		entry[mode]['lap_datas'] = self.lap_datas[id]
		entry[mode]['completed_laps'] = self.race_statuses[id].completed_laps
		entry[mode]['position'] = self.race_statuses[id].position
		entry[mode]['time'] = self.race_statuses[id].total_time

	# -------------------------------------
	def calc_deltas_for_grid_calculation(self, op, rs, grid_pos, entry):
		# -------------------------------------

		# Get time at position
		if grid_pos > entry['grid_pos']:
			time_at_position = entry['lap_datas'].time_at_position(rs.completed_laps, rs.position)
			sign_lead = 1
		else:
			time_at_position = self.lap_datas[op].time_at_position(entry['completed_laps'], entry['position'])
			sign_lead = -1

		# Calculate delta
		if time_at_position is None:
			delta = None
		else:
			delta = (entry['time'] - time_at_position) / 1000.0 * sign_lead

		return delta

# -------------------------------------
def _grid_sort_key(e):
	# -------------------------------------
	rs = e[1]
	return -rs.completion_race
