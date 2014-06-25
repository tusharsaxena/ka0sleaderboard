----------------------------
------------TODO------------
----------------------------

* Add user setting to manage update frequency (dt variable)
  - Perhaps have separate record and view update frequencies
* Add format string in config
* Add distance based deltas and distance driven
  - D:\Games\SteamApps\common\assettocorsa\content\tracks\nurburgring\ui\ui_track.json
* Add average speed column
* Add session delta & predicted lap time
* Invalid laps -> indicator
* Pits -> indicator
* Build configuration GUI
* Handle replays
* Handle delta timing better
* Fix RaceStatus.first_line_crossed for practice/hotlap modes
  - This should automatically fix COL_COMPLETION_LAP display
* Fix RaceStatus.number_of_laps for practice/hotlap modes
  - Handle COL_COMPLETION_RACE display in this case (use N/A?)
* Fix flickering of COL_COMPLETION_LAP when restarting a practice session

----------------------------
------------DONE------------
----------------------------

* GIT!
* sim_info.py -> SPageFileGraphic -> (i) isInPit (ii) currentSectorIndex (iii) lastSectorTime ==> Useless
* Fix configuration in code
* sim_info.py -> SPageFileStatic (i) sectorCount (ii) _carModel
* Split times in separate columns
* App icon
  - assettocorsa\content\gui\icons
* Colors - header rows, alternate rows, player row
* Handle resets better (specifically deltas)
* Remove best_mode from opponents.py
* Clean up code in opponents.py -> calc_deltas_for_grid (i.e. methodify it, instead of repeating the same code 3x)
* Rename classes to something more meaningful
* Colors - best split times
* Fix car name
  - D:\Games\SteamApps\common\assettocorsa\content\cars\abarth500\ui\ui_car.json
