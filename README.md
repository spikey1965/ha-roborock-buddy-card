# Roborock Buddy Card

[![HACS Default](https://img.shields.io/badge/HACS-Default-41BDF5?logo=homeassistantcommunitystore&logoColor=white)](https://hacs.xyz/) [![Validate](https://github.com/spikey1965/ha-roborock-buddy-card/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/spikey1965/ha-roborock-buddy-card/actions/workflows/validate.yml) [![Release](https://img.shields.io/github/v/release/spikey1965/ha-roborock-buddy-card)](https://github.com/spikey1965/ha-roborock-buddy-card/releases/latest) [![Downloads](https://img.shields.io/github/downloads/spikey1965/ha-roborock-buddy-card/total)](https://github.com/spikey1965/ha-roborock-buddy-card/releases) [![Buy me a coffee](https://img.shields.io/badge/Buy%20me%20a%20coffee-support-FFDD00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/bobgreggr)

A dashboard card for Roborock robot vacuums in Home Assistant. It shows a picture of your robot and its dock that follows what it's doing, in a clean or cartoon look (both free), plus the live map, tap-to-pick rooms, all the controls, dock and brush status, and a cleaning schedule you set up on the card itself.

[Step-by-step guide and live demo](https://mymediabuild.uk/home-assistant-roborock-buddy-card/) · [Leave a review](https://mymediabuild.uk/leave-a-review/?about=roborock) · [Buy me a coffee](https://buymeacoffee.com/bobgreggr)

Made by Bob at [My Media Build](https://mymediabuild.uk). If the card is useful to you, an honest review really helps.

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=spikey1965&repository=ha-roborock-buddy-card&category=plugin)

![Roborock Buddy Card: the robot on its dock with dock and care status on the left, controls and the schedule on the right](images/card.png)

> **Version 1.1.0: two looks, both free.** Clean (the default) follows your Home Assistant theme; Cartoon gives your robot a friendly face. Switch in the card's **Settings** tab, or set `style: cartoon`.
>
> **1.1.2:** the battery ring and the charging bolt work when Home Assistant isn't in English. Those two sensors get their names in your language (`sensor.x_bateria`, `sensor.x_akku`), so the card now finds them by their type. You can also set it yourself with `battery:`. Thanks to @Jerotron for the report and the fix idea ([#3](https://github.com/spikey1965/ha-roborock-buddy-card/issues/3)).
>
> **1.1.1:** the right dock picture for wash docks that Home Assistant gives no dock entities for (such as some Qrevo S docks). The card used to draw a plain charger; now it learns the dock the first time the robot washes its mops, and remembers it.
>
> **Version 1.0.0: a new look and layout.** It has been tested with a pretend robot; earlier versions run on my Qrevo S and Q7 L5+. Coming from 0.5? Your settings carry on working; `split: false`, `map_popup: false` and `acts_top: false` give the older layout. If something looks wrong, please [open an issue](https://github.com/spikey1965/ha-roborock-buddy-card/issues).

## What it does

- Two looks, both free (new in 1.1.0): **Clean** follows your theme, light or dark; **Cartoon** gives the robot a face, sleepy on the dock, smiling while it cleans and dizzy when it needs help. Pick one per robot in the card's Settings tab (saved for you, so it follows you to other screens), or set `style:`.
- A picture of your robot and dock that follows what it's doing: on the dock, charging, out cleaning, heading home, paused, stuck (a red warning triangle), washing or drying the mops, and dust clouds while the dock empties the bin.
- Water tank warnings: if your dock reports it, an empty clean water tank or a full dirty water tank is marked on the picture.
- It follows your Home Assistant theme, light or dark.
- A map pop-up: press **Map, rooms & zones** for the live map, your rooms, and the Zone, Wall and No-go tools.
- Four robot types, picked for you from your robot's own entities: mop-wash dock, self-empty dock, charger only, or no dock. If your dock has no entities of its own, the card learns it the first time the robot washes its mops or empties its bin (new in 1.1.1).
- Name your robot: tap the name tag and pick a name from the list (Dustbin Hoffman, Moptimus Prime, Jeeves…) or type your own.
- A status line that says what it's doing ("Cleaning · Kitchen", "Charging", "Drying the mops"), with a progress bar, and a red banner when it's stuck ("Main brush jammed").
- The live map, with its empty border trimmed off so the rooms are as big as possible.
- Tap rooms to clean them, numbered in the order you tap them, or one big **Clean all / Pause / Resume** button, plus Dock and Find.
- Picked rooms show on the map: they stay bright and the rest fade. The first time, the card asks you to tap that room on the map.
- Clean just a zone (new in 0.2.0): open the map, press **Zone**, tap the map for a 1 m box or drag one over the bit you want cleaned (up to five boxes), and press Clean. There's nothing to set up.
- Walls and no-go zones (new in 0.4.0): open the map, press **Wall** (an invisible wall) or **No-go**, tap the map for a 1 m wall or box (or drag to draw one), drag it to move it, drag the white dots to resize or turn it, then **Save to robot**. Up to 10 of each. Saving replaces all walls and no-go zones on the robot, including any drawn in the Roborock app (Home Assistant can't read those).
- Clean with, suction, mop water and cleaning pattern are icon buttons. The options that only make sense in the Roborock app (Custom, Smart mode) are left out. Robots that have no cleaning-mode setting in Home Assistant (for example the Saros 20) still get **Clean with: Vacuum / Vac + mop**: Vacuum turns the mop water off, and Vac + mop puts back the water level you last used. Schedules do the same.
- Cleaning pattern (new in 0.3.0): Standard, Deep, Deep+ or Fast, the same setting as the route in the Roborock app. It's always on the card and greys out while the robot only hoovers, because the pattern is for mopping.
- Dock and care status: dock errors, mop drying, clean water, water box and mop pads, and rings for the main brush, side brush, filter, sensors and dock strainer.
- A schedule on the card, with programmes like "07:00 weekdays: hoover the living room" or "12:00 every day: hoover the kitchen, then mop it". Each programme is a list of steps run one after another.
- English, Spanish, German, French, Polish, Hungarian or Italian (French thanks to @Akilarounet, Polish thanks to @Krzysztonek, Hungarian thanks to @tommykaa92; Italian new in 1.2.0, thanks to @Edsol): the card follows your Home Assistant language. Room names and your robot's name stay as they are.
- It works on phones, tablets and wall panels.

![The map pop-up with a no-go zone and an invisible wall](images/map.png)

![The four robot types: mop-wash dock, self-empty dock, charger only and no dock](images/robot-types.png)

![An empty clean water tank and a full dirty water tank, marked in red](images/tanks.png)

![The card on a phone in a dark and a light theme](images/themes.png)

![The Cartoon look: the robot smiling with rosy cheeks while it cleans](images/cartoon.png)

## The schedule

Each programme you make is saved as a normal Home Assistant automation (named "Robot: …"). It runs at its time even when no dashboard is open, it survives restarts, and you can see it in **Settings → Automations**.

- Pick the time, the days, and one or more steps. For each step: the rooms, hoover / hoover + mop / mop, suction, mop water, cleaning pattern and once or twice.
- Steps run one after another: it loads the right map, sets the mode, sends the rooms, waits for the robot to finish and settle on its dock, then starts the next step.
- If the robot isn't on its dock at the time (say it's been carried to another floor), the programme is skipped and you get a notification.
- Start from a suggestion (Morning, Lunchtime, Weekend) or press **New**. Each programme has an on/off switch, **Run now** and **Delete**.
- Automations you made yourself can show in the same list with their own switch (`also_show`).
- Saving, changing and deleting programmes needs a Home Assistant admin login. Anyone can see them.

<p align="center"><img src="images/schedule.png" alt="The schedule editor: name, time, days and steps with rooms, clean with, suction and passes" width="420"> &nbsp; <img src="images/name.png" alt="Name your robot: a list of name ideas or type your own" width="420"></p>

## What you need

- A Roborock robot vacuum on Home Assistant's own **Roborock** integration (Settings → Devices & services → Add integration → Roborock).
- Home Assistant 2025.1 or newer. The Q7 M5 family needs a recent version (2026.10 has it).

| Robot | Status |
|---|---|
| Qrevo, QV, S and Saros series | Tested on a Qrevo S (mop-wash dock) |
| Q7 M5 / M5+ / L5 family | Tested on a real Q7 L5+ (add `dock: empty`). Different room-clean command, no "emptying" status |
| Other Q-series | Should work if the Roborock integration supports your robot |

## Install

### Marketplace (easiest)

Roborock Buddy Card is in the default Marketplace (HACS) list, so you can search for it:

1. Go to **Settings → Marketplace** and search for **Roborock Buddy Card**.
2. Open it and click **Install**. Refresh your browser.

Or click the button above, which opens the card in Marketplace for you.

Marketplace installs version 1.2.1.

The first time you use Marketplace, tick **I understand the risks and agree** and click **Continue**.

On a version older than 2026.11, Marketplace is still called HACS: search there and use **Download** in place of Install. If your HACS doesn't find it yet, add it by link instead: **⋮ → Custom repositories**, paste `https://github.com/spikey1965/ha-roborock-buddy-card` and choose the type **Dashboard**.

### By hand

1. Download `roborock-buddy-card.js` from the [latest release](https://github.com/spikey1965/ha-roborock-buddy-card/releases) and copy it to `config/www/roborock-buddy-card/`.
2. **Settings → Dashboards → ⋮ → Resources → Add resource**: `/local/roborock-buddy-card/roborock-buddy-card.js?v=1.1.6`, type **JavaScript module**.
3. Refresh your browser.

## Add the card

With one robot, this is all you need:

```yaml
type: custom:roborock-buddy-card
```

With two robots, or a robot that has a map for each floor:

```yaml
type: custom:roborock-buddy-card
name: Downstairs
entity: vacuum.dusty
map: Map 0
also_show:
  - automation.my_evening_clean
notify: notify.mobile_app_my_phone
```

## Options

Every option is optional.

| Option | What it does | Example |
|---|---|---|
| `entity` | The vacuum to show. Leave it out if you have only one Roborock. | `vacuum.dusty` |
| `find` | Instead of `entity`: pick the robot by a word in its entity ID, name or model. | `"q7\|upstairs"` |
| `name` | The card's title. | `Downstairs` |
| `style` | The look: `clean` (the default), `cartoon` or `native` (flat, without the inner boxes). A look picked in the card's Settings tab wins, until you change this. | `native` |
| `show_look` | `false` hides the Look buttons, so the card always uses `style`. | `false` |
| `compact` | `true` makes the card shorter. It works with any `style`. | `true` |
| `robot_name` | The name on the name tag, if you don't want to rename the robot in Home Assistant. | `Dusty` |
| `map` | Pin the card to one of the robot's maps (rooms and picture), and load that map before cleaning. For robots with a map per floor. | `Map 1` |
| `map_height` | The smallest height of the map, in pixels (default 300). | `260` |
| `zones` | `false` hides the Zone button. | `false` |
| `no_go` | `false` hides the Wall and No-go tools (the plain Zone button comes back). | `false` |
| `map_popup` | On normally: the map and rooms open in a pop-up. `false` puts the map on the card. | `false` |
| `split` | On normally: status and battery at the top of the right-hand column. `false` gives a title strip across the top. | `false` |
| `acts_top` | On normally: Clean all, Dock and Find under the status. `false` puts them lower down. | `false` |
| `map_rotate` | Turn the map clockwise: `90`, `180` or `270`. | `90` |
| `carry` | `true` for a robot you carry to this floor: it won't start while it's on its dock, and the picture shows no dock. | `true` |
| `mode` | Set the cleaning mode before every clean from this card. | `vacuum` |
| `skip` | Room IDs to leave out of the room list and "Clean all". | `[19]` |
| `battery` | The battery sensor, if the card picks the wrong one or none. Normally found for you. | `sensor.dusty_bateria` |
| `dock` | Force the picture: `wash`, `empty`, `charger` or `none`. Normally picked for you, or learned from what the robot does. | `empty` |
| `schedule` | `false` hides the schedule. | `false` |
| `also_show` | Your own automations to list (with a switch) in the schedule. | `[automation.evening_clean]` |
| `notify` | A notify service to tell you when a programme is skipped. | `notify.mobile_app_phone` |
| `dock_hours` | Shown in the reminder on mop steps if your dock only has power at certain times. | `00:30-07:30` |
| `bin_helper`, `bin_every` | For robots without a self-empty dock: an `input_number` helper that remembers when you last emptied the bin, and how many runs between emptying (default 2). An **Emptied** button appears on the card. | `input_number.bin_emptied`, `3` |
| `where` | Shown in the "no map yet" message. | `upstairs` |
| `language` | The card's language: `en`, `es`, `de`, `fr`, `pl`, `hu` or `it`. Normally it follows your Home Assistant language. | `es` |

## Good to know

- **Renaming** from the card changes the robot's name in Home Assistant (the device name). The Roborock app keeps its own name, and entity IDs don't change.
- **Room names** come from the Roborock app. Name your rooms there; if new names don't show, reload the Roborock integration.
- **Mopping on a schedule** needs the dock to have power so it can wash the pads afterwards.
- **Zones** line up by themselves: the card finds the robot on Home Assistant's map and asks it where it is. Press Zone while the robot is standing still (on its dock is fine). The Q7 family can't clean zones from Home Assistant, so there's no Zone, Wall or No-go for it.
- **Walls and no-go zones** use the same line-up as zones. The card remembers what it saved for each Home Assistant user; another user starts with an empty list, and saving from there replaces what's on the robot.

## Languages

The card speaks English, Spanish (*español*), German (*Deutsch*), French (*français*), Polish (*polski*), Hungarian (*magyar*) and Italian (*italiano*), and follows the language set in your Home Assistant profile. To pick one for a single card, add `language: es` (or `de`, `fr`, `pl`, `hu`, `it`, `en`). Anything without a translation stays in English.

The card isn't taking new languages at the moment. If a word came out wrong in one of these, open an issue with the correction. Each language has its own file in [src/locales](src/locales). Thanks to @pater79 for asking for Spanish.

## Support

This is a free card I make in my own time. I fix faults when I can, but I'm not taking feature requests at the moment. If something is broken, please open an issue.

Using this card? [Leave a review](https://mymediabuild.uk/leave-a-review/?about=roborock) or give the project a star. Both help other people find it.

If the card saves you time, you can [buy me a coffee](https://buymeacoffee.com/bobgreggr). Thank you!

## Thanks

Thanks to the Home Assistant Roborock integration and python-roborock developers, who make all of this possible. The robot pictures are made for this card; Roborock is a trademark of its owner and this project isn't connected to them.

## Licence

GPL-3.0-or-later, see [LICENSE](LICENSE). Copyright (C) 2026 My Media Build. Up to and including v1.1.1 it was released under the MIT licence.
