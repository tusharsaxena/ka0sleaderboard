# !/usr/bin/env python
# -*- coding: utf-8 -*-

# -----------------------------------------------------------------------------
# Title       : race_status.py
# Author      : aDd1kTeD2Ka0s (add1kted2ka0s@gmail.com)
# Date        : 20-Jun-2014
# Description : Ka0s Leaderboard - Race Status
#             : Original code by Rombik
# -----------------------------------------------------------------------------

# -------------------------------------
# Imports
# -------------------------------------

import ac
import acsys
import itertools

from .config import *
from .sim_info import info
from .utils import Signal, log

# -------------------------------------
class RaceStatus:
	# -------------------------------------

	# -------------------------------------
	def __init__(self, car_id=0):
		# -------------------------------------
		self.counter = itertools.count()
		self.on_new_lap = Signal()
		#self.on_restart = Signal()
		#self.on_first_line_cross = Signal()

		self.car_id = car_id
		self.car_name = ac.getCarName(self.car_id)
		self.track_name = ac.getTrackName(self.car_id)
		self.track_configuration = ac.getTrackConfiguration(self.car_id)
		self.driver_name = ac.getDriverName(self.car_id)
		self.number_of_laps = info.graphics.numberOfLaps if info.graphics.numberOfLaps > 0 else 2
		"""
		self.completion_lap = 0
		self.completion_race = 0
		self.last_splits = ac.getLastSplits(self.car_id)
		self.current_splits = ac.getCurrentSplits(self.car_id)
		self.live_splits = ac.getCurrentSplits(self.car_id)
		self.split_count = len(ac.getCurrentSplits(self.car_id))
		self.inprogress_split = 0
		self.first_line_crossed = False
		self.position = self.last_lap = self.best_lap = self.current_lap = 0
		self.completed_laps = 0
		"""
		self.reset()

	# -------------------------------------
	def reset(self):
		# -------------------------------------
		#self._restart_handled = False
		self._lap_handled = False
		self._last_lap_number = 0
		self._total_time = 0
		self._first_line_handled = False

		self.completed_laps = 0
		self.completion_lap = 0
		self.completion_race = 0
		self.last_splits = ac.getLastSplits(self.car_id)
		self.current_splits = ac.getCurrentSplits(self.car_id)
		self.live_splits = ac.getCurrentSplits(self.car_id)
		self.split_count = len(ac.getCurrentSplits(self.car_id))
		self.inprogress_split = 0
		self.first_line_crossed = False
		self.position = 0
		self.last_lap = 0
		self.best_lap = 0
		self.current_lap = 0
		log('RaceStatus.reset()')

	# -------------------------------------
	def on_update(self, dt, inf=float('inf')):
		# -------------------------------------
		self.current_lap = ac.getCarState(self.car_id, acsys.CS.LapTime)
		if self.current_lap == -1:
			return

		self.position = ac.getCarState(self.car_id, acsys.CS.NormalizedSplinePosition)
		self.last_lap = sum(ac.getLastSplits(self.car_id))
		self.best_lap = ac.getCarState(self.car_id, acsys.CS.BestLap)
		self.completed_laps = ac.getCarState(self.car_id, acsys.CS.LapCount)
		self.number_of_laps = info.graphics.numberOfLaps if info.graphics.numberOfLaps > 0 else 1

		if self.first_line_crossed == False and self.completed_laps == 0 and self.position <= 0.01:
			self.first_line_crossed = True
		if self.first_line_crossed == True:
			self.completion_lap = self.position * 100
			self.completion_race = (self.completed_laps + self.position) / self.number_of_laps * 100
		else:
			self.completion_lap = (1 - self.position) * 100 * -1
			self.completion_race = (1 - self.position) / self.number_of_laps * 100 * -1

		self.last_splits = ac.getLastSplits(self.car_id)
		self.current_splits = ac.getCurrentSplits(self.car_id)

		self.inprogress_split = -1
		for i, current_split in enumerate(self.current_splits):
			if current_split == 0:
				if self.inprogress_split == -1:
					self.inprogress_split = i
				if self.inprogress_split == i:
					self.live_splits[i] = (self.current_lap - sum(self.current_splits))
				else:
					if PREVIOUS_LAP_SPLITS_DECAY:
						# Use this code path if you want the previous lap splits to persist for 'X' seconds
						if self.current_lap < PREVIOUS_LAP_SPLITS_DECAY_TIME:
							self.live_splits[i] = self.last_splits[i]
						else:
							self.live_splits[i] = 0
					else:
						# Use this code path if you want the previous lap splits to persist until you enter that sector
						self.live_splits[i] = self.last_splits[i]
			else:
				self.live_splits[i] = current_split

		"""
		if info.graphics.sessionTimeLeft == inf:
			if not self._restart_handled:
				self._reset()
				log('Race_status : Restart {}'.format(self.car_id))
				self.on_restart.emit()
				self._restart_handled = True
		else:
			self._restart_handled = False
		"""

		is_new_lap = self.completed_laps > self._last_lap_number or (self.current_lap and self.current_lap < 300)
		if is_new_lap and not self._lap_handled:
			self._lap_handled = True
			self._last_lap_number = self.completed_laps
			self._total_time += self.last_lap
			log('New lap {}'.format(self.car_id))
			self.on_new_lap.emit()
		if not is_new_lap:
			self._lap_handled = False

	# -------------------------------------
	@property
	def session_key(self):
		# -------------------------------------
		return '-'.join([self.track_name, self.track_configuration, self.car_name])

	# -------------------------------------
	@property
	def total_time(self):
		# -------------------------------------
		return self._total_time + self.current_lap

	# -------------------------------------
	def __str__(self):
		# -------------------------------------
		return 'id: {}, laps: {}, pos: {:.5f}, current: {}, last: {}, best: {}'.format(self.car_id, self.completed_laps, self.position, self.current_lap, self.last_lap, self.best_lap)
