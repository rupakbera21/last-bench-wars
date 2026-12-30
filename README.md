<div align="center">

# Last Bench Wars · V11.9

[V11.9 audio, hand animation and test guide](docs/release119.md)

[Meera dialogue timing and triggers](docs/meera119.csv)

[Monty dialogue timing and triggers](docs/monty119.csv)

[Chintu dialogue timing and triggers](docs/chintu119.csv)

[Controls](#how-to-play) · [Balance tests](tests/balance17.py)

**Class VIII B · Four seconds to aim · One teacher watching**

[**Play Last Bench Wars**](https://lastbenchwars.vercel.app/) &nbsp; · &nbsp; [Run locally](#run-locally) &nbsp; · &nbsp; [Contribute](CONTRIBUTING.md) &nbsp; · &nbsp; [Report a bug](https://github.com/rupakbera21/last-bench-wars/issues/new)

![View from the back bench with the elastic drawn and the four-second timer running](docs/aim.jpg)

</div>

Someone took Chintu’s tiffin. From the back row, you have a few sheets of notebook paper and a clear view of the blackboard. Fold a shot, watch for Sen Sir’s shoulder to move, and decide whether to hide or risk one more second of aim.

Last Bench Wars is a single-player browser game set in an Indian classroom. Play in landscape on a phone or use a mouse and keyboard. Menus and instructions switch between English and Hindi. The characters speak Hindi.

Chintu opens his spiral notebook to tell the story. Each of the four missions and six School Life periods has a three-panel prologue. Select the illustrated strip or location on the briefing screen to replay it. Comic sheets load on demand, so the main menu can open before the illustrations download.

| A missing lunchbox | A last-second shot |
| --- | --- |
| ![Chintu and Monty in the opening comic of Back Bench](docs/comic.jpg) | ![The cinematic camera tracks a folded paper shot across the classroom](docs/flight.jpg) |
| Follow the story across four missions, then take on six School Life periods. | The final shot slows down so you can follow the same simulated flight to impact. |

## How to play

Start with Chintu’s tutorial or open **Practice** to try locked equipment. The Pencil Box pairs six ammo types with four launchers. Each of the six playable students has a different ability.

| Action | Mouse and keyboard | Touch |
| --- | --- | --- |
| Fold notebook paper or card stock | Move down over the sheet twice, once per arrow. No click needed. | Swipe down once per fold. |
| Load another item | Sweep right over the item. | Swipe right. |
| Aim | Click Tuck, then Pull. Move the cursor. | Tap Tuck, then Pull. Drag to aim. |
| Hide or return | H or the on-screen button | Hide or Resume |
| Dodge an incoming paper shot | Space | Dodge |
| Use an ability | F | Ability button |
| Pause | P | Pause |

The band releases after **four seconds**. Aim sets the direction. Distance, drag and the first object in the path determine where your shot lands. Hiding pauses the release timer.

**Watch Sen Sir.** He sometimes turns halfway and goes back to writing. A direct hit adds 70 suspicion points and freezes decay for four seconds. Hiding then lowers suspicion slowly. If he sees you hit him or that hit fills the meter, the duster ends the round. Dodge only works against paper.

## Run locally

Use Python 3.11 or newer. The repository keeps game media separate. Download the verified assets before starting the server. The game itself runs in the browser without a build step.

```sh
git clone https://github.com/rupakbera21/last-bench-wars.git
cd last-bench-wars
python fetch_assets.py
python -m http.server 8152 --bind 127.0.0.1 --directory public
```

Open [localhost:8152](http://localhost:8152/). The download script checks each asset against media.json and skips existing matching files. A local 404 for the Vercel Analytics script is expected.

Guest saves live in this browser’s local storage. Clearing site data removes progress. Previously loaded scenes can work offline. New equipment, unseen scenes and streamed audio may still need a connection.

## Test the game

```sh
python -m pip install playwright
python -m playwright install chromium
python tests/run.py
```

Stop the local server first. The test runner uses port 8152 and a temporary profile for every run. Set `CHROME_PATH` to use an existing Chromium executable.

| Test | Coverage |
| --- | --- |
| [First tap](tests/unlock18.py) | Sound when autoplay is blocked |
| [Audio](tests/audio18.py) | Menu and dialogue audio levels, mute, unmute and scene changes |
| [Fallback](tests/fallback18.py) | Native playback after a failed decode |
| [First play](tests/first_run.py) | Real-time menu, character selection, tutorial, mission briefing, Hide and Resume |
| [Equipment](tests/gestures.py) | 24 combinations, wrong-direction input, loading, timed release and a practice hit |
| [Comic playback](tests/comics.py) | Seven notebook panels, ten three-panel scenes, delayed reveals, replay, skip and automatic continuation |
| [Teacher](tests/teacher.py) | Monty and Meera reactions, mission comics, suspicion hold and decay, duster, reputation penalty and retry |
| [Progress](tests/mission.py) | Mission win, saved progress and offline Practice after caching |

Each scenario runs with mouse input and an emulated touch viewport. The last three use controlled game state or time to reproduce specific situations. Device testing is still important for frame pacing, audio and browser gestures.

## Inside the project

The runtime is plain JavaScript and Canvas 2D. In [public/index.html](public/index.html), start with these functions.

| Area | Entry points |
| --- | --- |
| Flight planning, simulation and first contact | `plan`, `tick5`, `impact5` |
| Teacher checks and suspicion | `staff`, `danger`, `punish` |
| Comic transitions and hand animation | `comic13`, `drawRig10` |
| Packed WebP frame loading | `getWeb`, `manifests` |

To deploy, fetch the assets and serve **public/** over HTTPS. The [manifest](public/app.webmanifest) and [service worker](public/sw.js) handle installation and caching. Bump the cache version when shipping changes. The official deployment loads Vercel Web Analytics.

## Contributing and reuse

Please read the [contribution guide](CONTRIBUTING.md). For a gameplay bug, include the mission, student, equipment, browser and steps to reproduce it.

The original game code is [MIT licensed](LICENSE). Screenshots, character designs, branding, renders and audio have [separate terms](RIGHTS.md). [Font notices](public/OFL.txt) are included.

Maintained by [Rupak Bera](https://github.com/rupakbera21).
