# Last Bench Wars V11.9

The game uses one dialogue channel for Hindi voices. Menu controls and gameplay instructions can switch languages. The scripts keep Hindi dialogue on screen. A tap or keypress enables sound when the browser blocks autoplay.

| Speaker | Cues | Where to hear them |
| --- | ---: | --- |
| [Chintu](chintu119.csv) | 32 | Notebook, tutorial, missions, School Life, warnings and tips |
| [Monty](monty119.csv) | 6 | Home, Back Bench, hit, maths and free period |
| [Meera](meera119.csv) | 4 | Home, hit and final reveal |
| [Kabir](kabir119.csv) | 4 | Mission 2, library, glasses hit and combo |
| [Veer](veer119.csv) | 4 | Mission 2, computer lab, hit and combo |
| [Zoya](zoya119.csv) | 3 | Mission 3, canteen and the reply to Chintu on the Notes tab |
| [Sen Sir](sen119-full.csv) | 3 | Mission 4, exam and final teacher hit |
| [Teaching](sen119-teaching.csv) | 8 | A quiet gap while writing during a maths lesson |
| [Turning](sen119-turning.csv) and [suspicion](sen119-suspicion.csv) | 20 | Turns, feints and warnings based on suspicion |
| [Direct hits](sen119-directhit.csv) | 8 | A paper shot hits Sir outside the winning shot |
| [Names](sen119-names.csv) and [duster](sen119-duster.csv) | 47 | 29 classmates, 6 avatars, Chintu, one common response and 10 reactions |

The duster sequence resolves the actual occupant of a desk or the selected player. It waits for the name and aligns the throw with the response. Sen Sir does not speak during Roy Ma’am’s lesson or teacher-free periods. Skipping a comic, leaving a scene or muting intentionally cancels its voice.

Pull rendering blends the two nearest Blender poses for each hand, aligning the fingers before compositing. The aim offset starts during the lift. The shot uses the original pointer coordinates and the four-second timer.

## Additional checks

Serve public on port 8152. From tests, run the following in a separate terminal. Append touch after any test arguments for mobile emulation.

```sh
for actor in kabir veer zoya; do python cast119.py "$actor"; done
for group in names teacher turns caught story; do python sen119.py "$group"; done
python pull119.py
python save119.py
python queue119.py
```

Voice tests use browser audio buffers, elapsed playback time, on-screen captions and controlled events. Touch tests emulate a landscape phone in Chromium. Physical device frame rates and audio latency vary.
