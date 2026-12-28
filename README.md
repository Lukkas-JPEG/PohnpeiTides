# Tides of Pohnpei

**A Micronesian campaign for Crusader Kings III · Florin 1.21.2 · v0.1.0**

Start with one of four rival chiefdoms on Pohnpei, take command of the Saudeleur court, or challenge it from across the sea. Bring the islands under one crown and complete **Nan Madol**, a court of basalt walls and canals built on artificial islets.

[Installation](#installation) · [Campaign guide](GUIDE.md) · [County and ruler list](map_integration/counties.csv) · [Report an issue](https://github.com/Lukkas-JPEG/PohnpeiTides/issues)

![Map of the seven duchies from Belau in the west to the Marshall Islands in the east](map_integration/islands.svg)

*The mod adds 16 counties, 28 baronies and 20 navigable sea zones. This survey uses the mod’s province data. Small islands are enlarged and distances compressed for play.*

## Choose your start

| Start | Your opening move |
| --- | --- |
| **867** | Pick an independent chief on Pohnpei. Unite Madolenihmw, Sokehs, Salapwuk and Wene before looking overseas. |
| **1066** | Begin in **Madolenihmw** as the Saudeleur, with three local vassals. This is the recommended first campaign. |
| **1178** | Defend the Saudeleur court or build a rival power in Yap, Chuuk, Kosrae, the Marianas, Belau or the Marshall Islands. |

## Unite the Tangata Moana

The Kingdom of Micronesia begins unformed. Hold its crown, control all 16 counties and reach High or Absolute Tribal or Crown Authority. As an independent adult at peace, spend **1,000 prestige and 500 piety** to take the decision once per campaign.

The kingdom becomes **Tangata Moana**, the People of the Deep Ocean. The new culture inherits innovations from the founder and the islands. Island counties and landed vassals based there adopt the founder’s faith and rite. Authority becomes Absolute, county control rises and Nan Madol fills the Great District slot at Madolenihmw, replacing any previous Great District there.

### Life and warfare across the reefs

- **Seven starting cultures** share a tradition of reading the swell. Pohnpeian breadfruit groves help provision armies and basalt walls strengthen garrisons.
- **Three regiments** reward different tactics. Use Saudeleur Warriors in broken terrain, Koa Warriors to hold jungle approaches and Outrigger Raiders to pursue enemies after landing. A raider landing gives the ruler’s skirmishers 30% extra damage for 30 days.
- **Five holy sites** connect the Rites of Nahnisohn Sapw across Pohnpei, Kosrae, Chuuk, Yap and Majuro.

## Installation

> **Source release for CK3 Florin 1.21.2.** The installer builds the map on your computer using your own game files. Downloading the ZIP alone does not install the map. Use a new campaign and disable other map replacements.

1. Install 64-bit Python 3.10 or 3.11. Close CK3 and its launcher.
2. [Download the ZIP](https://github.com/Lukkas-JPEG/PohnpeiTides/archive/refs/heads/main.zip) or clone this repository. Rename the extracted folder to **PohnpeiTides** and put it in your CK3 user mod directory. On Windows, the folder layout should look like this.

   ~~~text
   Documents/Paradox Interactive/Crusader Kings III/mod/
   └── PohnpeiTides/
       ├── descriptor.mod
       ├── install.py
       └── map_integration/
   ~~~

3. Open PowerShell inside **PohnpeiTides**. Replace the example game path with the installation folder containing both **game** and **launcher**.

   ~~~powershell
   python -m pip install -r requirements.txt
   python install.py "C:\Program Files (x86)\Steam\steamapps\common\Crusader Kings III"
   ~~~

4. Wait for the verification checks to pass. The installer creates **PohnpeiTides.mod** beside the project folder. If that descriptor already exists, it is preserved. Check its path if you moved the mod.
5. Enable **Tides of Pohnpei** in your playset and start a fresh campaign. Find Pohnpei east of Chuuk.

The installer reads the game installation and writes the generated layers into the mod. Rebuilding overwrites generated map and history files. Keep local edits backed up and keep the generated CK3 layers out of public uploads.

## Testing and project status

**Offline checks cover** map connectivity, province definitions, height data, titles, starting characters, holy sites, regiment assets and decision links. In-game rendering, AI pathfinding, combat triggers and succession still need playtesting. English localization is included. All Under Heaven enables the local Maritime Way of Life tradition, with Seafarers as the fallback.

For a quick test on a **separate save**, choose **Decisions → DEBUG → Open Pohnpei Test Tools**. With the recommended 1066 start, choose **Prepare Tangata Moana Unification**, then take the regular major decision. Closing the tools hides them. Reload your save to undo changes.

## Historical context

This is an alternate-history interpretation of Micronesia. The dates, rulers, shared faith and pilgrimage network include fictional choices. The [campaign guide and reading list](GUIDE.md#reading) explain the inspiration behind Nan Madol, navigation and island life.

When reporting a problem, include the CK3 version, start date, ruler, enabled DLC and mods, and the steps that led to it. For installation issues, include the first failed check and remove personal file paths.
