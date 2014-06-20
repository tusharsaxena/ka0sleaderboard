#!/usr/bin/env python
# -*- coding: utf-8 -*-

# -----------------------------------------------------------------------------
# Title       : delta_roc.py
# Author      : aDd1kTeD2Ka0s (add1kted2ka0s@gmail.com)
# Date        : 20-Jun-2014
# Description : Ka0s Leaderboard - Main AC application
#             : Original code by Rombik
# -----------------------------------------------------------------------------

from collections import deque

# -------------------------------------
class DeltaROCAggregator:
# -------------------------------------
	"""
	Calculates rate of change of delta (delta of delta) and does smoothing by calculating moving average
	"""

	# -------------------------------------
	def __init__(self, period=60):
	# -------------------------------------
		self.buffer = deque(maxlen=period)
		self._last = 0.0

	# -------------------------------------
	def update(self, delta, dt=0.01):
	# -------------------------------------
		self.buffer.append((self._last - delta) / dt)
		self._last = delta
		return sum(self.buffer) / len(self.buffer)

	# -------------------------------------
	def clear(self):
	# -------------------------------------
		self.buffer.clear()

# -------------------------------------
def roc_to_color(roc, factor=3):
# -------------------------------------
	r = g = b = 1.0
	scaled_abs_roc = min(abs(roc * factor), 1.0)
	b -= scaled_abs_roc
	if roc < 0:
		g -= scaled_abs_roc
	elif roc > 0:
		r -= scaled_abs_roc
	return r, g, b
