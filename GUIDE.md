# Tides of Pohnpei · Micronesia map · CK3 Florin 1.21.2

This local build adds 16 counties in seven duchies, 28 baronies and 20 navigable sea provinces inside the former impassable Pacific. Original map dimensions are unchanged. See [the survey](map_integration/islands.svg) and [county assignments](map_integration/counties.csv). The survey depicts mod data, not an in-game screenshot.

Use a fresh 867, 1066 or 1178 campaign. In 1066 or 1178 choose any ruler and find Madolenihmw on Pohnpei east of Chuuk. The Saudeleur hold Nan Madol and the duchy with three local vassals. In 867 the four chiefdoms are independent. The other island chiefs are independent in each start. The Kingdom of Micronesia is a formable de jure grouping, never a pre-existing unified state. Nan Madol starts as a tribal capital. Unification completes its monument. It has no custom 3D model.

The map enlarges small islands and shortens eastern distances for selection and naval gameplay. Coral atolls are represented by groups of islets. This is an illustrative projection. Rulers, dates, families and heirs are provisional gameplay assignments, including an early, legendary Olosohpa in 1178. Six neighboring culture tags temporarily use an Austronesian language group, a shared Pohnpeian name pool and the existing Rites of Nahnisohn Sapw. The shared faith is a gameplay choice for this archipelago. Local religious differences are outside this build.

## Local build and compatibility

Do not combine with other map replacements. The mod supplies local overrides for province colors and definitions, sea classification, island pathfinding groups, editor and packed heights, terrain detail layers and locator sets. Use the [prebuilt release](https://github.com/Lukkas-JPEG/PohnpeiTides/releases/tag/v0.1.0) for normal installation. The map layers are included there and excluded from Git source archives. The game installation is read only. The Pacific surround override removes edge clouds, shadows and flat-map clipping across the archipelago while retaining the distant edge fade. World dimensions, vanilla land and existing province IDs are preserved. The game may need to rebuild navigation data. The editor's generated terrain masks, cached nodes and decorative coastline objects were not rebuilt. No game launch was performed.

For optional source builds only, use Python 3 with Pillow and NumPy in map_integration. Run verify_map.py with the CK3 installation root followed by this mod root. build_map.py takes the same arguments and regenerates the map from the supported installation plus the existing culture and integration files. It overwrites generated files. preview.py takes the mod root only. Offline checks cover province colors and isolation, maritime adjacency, locator placement, elevation against packed tiles, terrain blends, titles and holy sites. Renderer, AI pathfinding, succession, map cache and save compatibility remain untested.

## Life around the lagoon
Pohnpei is a high island in the eastern Carolines. Breadfruit groves, preserved fruit, yams and taro supported households and seasonal tribute. Matrilineal clans connected households across islands. The communal ethos models cooperation. CK3 marriage and inheritance rules remain separate. The short name pool mixes names from oral tradition, titles and fictional names. Regional artwork and the faith icon are placeholders.

All seven cultures use a local variant of Maritime Way of Life with All Under Heaven and Seafarers otherwise, matching the vanilla Austronesian DLC branch. The six neighboring cultures also use Dexterous Fishermen. All seven use Readers of the Swell for penalty-free landings and 5% extra naval speed. With Maritime Way of Life this totals 30% faster naval movement. Both vanilla branches reduce embarkation costs by 85%. No land movement speed bonus. Breadfruit for the Lean Season adds 25% supply capacity, 15% agricultural taxes and 10% prosperity growth. Walls of Columnar Basalt cuts building gold costs by 10% and adds 15% garrison size. These are balance decisions. Fruit and basalt use native modifiers, with no new trade goods.

## Court and other sacred places
Oral accounts link the Saudeleur court to Nahnisohn Sapw, a deity of agriculture. Nahn Samwohl, the sacred eel, received offerings at Idehd. Nahn Sapwe is a distinct thunder deity associated with the overthrow of the Saudeleurs. Nahn Ullap governs the sea. The in-game name Rites of Nahnisohn Sapw is descriptive. It represents one court tradition within a larger world of clan spirits, sacred stones and independent priests. The three tenets model ancestor worship, sacred landscapes and collective rites. Default social doctrines, virtue choices and CK3 deity slots are gameplay approximations, not claims about customary law or the historical pantheon.

## Island holy sites

All five county references are installed in the faith and holy site definitions. Idehd and Leluh are the eminent sites.

| County | Site | Faith bonus | Basis |
|---|---|---|---|
| c_pni_madolenihmw | Idehd at Nan Madol | +1 monthly piety | Court offering place |
| c_pni_ratak | Navigators’ School, Majuro | +1 learning | Fictional school for reading waves and stars |
| c_pni_chuuk | Council of Chuuk Lagoon | +1 diplomacy | Fictional meeting place for lagoon communities |
| c_pni_yap | Stone Paths of Yap | −5% construction gold | Fictional pilgrimage celebrating stonework |
| c_pni_kosrae | Leluh | +5% naval movement | Kosraean mortuary centre, fictional cross-island pilgrimage |

Leluh belongs to Kosrae’s own tradition. Its inclusion does not imply Saudeleur control. The pilgrimage network is a gameplay invention. Site bonuses require the CK3 holy site conditions. Actual control and bonuses depend on in-game conditions.

## Reading
- [National Park Service · Nan Madol and the court deities](https://www.nps.gov/places/nan-madol.htm)
- [David Hanlon · Upon a Stone Altar, chapter 4](https://manifold.uhpress.hawaii.edu/read/3a2a84de-48f0-47cc-b81a-2549e932d029/section/e8b9c5b5-4383-473b-ad29-cd6be5566b97)
- [Hanlon · glossary, including Nahn Samwohl](https://www.degruyterbrill.com/document/doi/10.1515/9780824883911-018/pdf)
- [Micronesian Seminar · Summoning the Powers Beyond, Pohnpei chapter](https://www.micsem.org/pubs/books/Summoning%20the%20Powers%20Beyond.pdf)
- [Pohnpei Historic Preservation Office · The Book of Luelen](https://hpo.pohnpeistate.gov.fm/wp-content/uploads/2025/03/The-Book-of-Luelen.pdf)
- [Petersen · Micronesia’s Breadfruit Revolution](https://www.micsem.org/pubs/articles/historical/frames/breadfruitrevfr.htm)
- [UNESCO · Carolinian canoe making and navigation](https://ich.unesco.org/en/RL/carolinian-wayfinding-and-canoe-making-01735)
- [Smarthistory · basalt sourcing](https://smarthistory.org/nan-madol/)
- [Australian Museum · Leluh tombs](https://australian.museum/blog-archive/science/corals-of-kosrae-the-lelu-ruins/)

## Saudeleur Warriors
Readers of the Swell unlocks this regiment for all seven starting cultures and Tangata Moana, including the Seafarers fallback. The local Maritime Way of Life retains the maritime bonuses without granting Pesilat. Vanilla cultures keep their original recruitment. A fresh campaign is recommended as culture traditions are saved.

Each regiment level fields 100 skirmishers. Hardwood spears, shark teeth and slings inform their jungle attack, hill pursuit and ability to cover withdrawals in wetlands. Standard skirmisher costs apply. The supplied artwork appears on the unit card and icons. The army on the map uses the existing regional models. The equipment and styling follow the supplied creative brief.

## Unite the Tangata Moana

This alternate-history major decision appears for players with an island capital or the Kingdom of Micronesia. An independent adult at peace must hold that kingdom, completely control the 16 original counties and have High or Absolute Tribal or Crown Authority. The cost is 1,000 prestige and 500 piety. Only one ruler per campaign can take it.

The kingdom takes the name Tangata Moana (People of the Deep Ocean). Its title ID, vassal structure and capital stay intact. The founder's realm moves to Absolute Authority and the 16 counties gain 100 Control each. The founder, island counties and landed vassals based in those counties adopt Tangata Moana culture. The counties and those vassals take the founder's current faith and rite, including any reforms. Other counties and unlanded relatives keep their identities.

The new culture uses Pohnpeian language and names, combines the starting island traditions and inherits innovations from the founder and the cultures present in the islands at unification. The original campaign starts remain unchanged.

Nan Madol is completed immediately in barony 13491. It takes the Great District slot, replacing any previous Great District there. Its walls grant +2 fort level, +5 defender holding advantage and +25% garrison size. The county receives +10 baseline control. Its holder receives +10% monthly prestige and piety gain.

## Toa of the Reefs

All seven starting cultures and Tangata Moana have this combat tradition. The standard heavy troop recruitment restriction covers armored footmen, heavy cavalry and elephant units that check it. Koa use a separate unlock. Plate Armor remains in the shared innovation tree. Existing regiments are retained.

* Koa Warriors field 100 heavy infantry with 35 damage and 48 toughness. Jungle adds 24 damage and 22 toughness, hills add 12 and 14, and plains add 10 and 12. These terrain bonuses also apply inland. CK3 uses those three terrains across the 28 island baronies. The tradition adds 8 coastal Advantage for the whole force.
* Outrigger Raiders field 100 skirmishers with 38 pursuit and 35 screen. Base maintenance costs 0.05 gold at rest and 0.15 raised. The landing script tracks a raider army entering sea and then land. The 30-day 30% damage bonus applies to the owner's skirmishers, including other armies. Both new units use existing game illustrations.
* Controlled Territory Defender Advantage adds 4 points. At the Florin damage scaling of 5% per point, that contributes 20 percentage points to the advantage calculation. It does not multiply current Advantage by 1.2.

## DEBUG decisions

As a landed player in a normal game, scroll to the bottom of Decisions and choose DEBUG → Open Pohnpei Test Tools. The group header folds like other CK3 decision groups. Close Pohnpei Test Tools hides the shortcuts for this ruler. Use a separate save and reload it to undo changes.

For a full test, start as the independent ruler of Madolenihmw in 1066. Choose Prepare Tangata Moana Unification, then Unite the Tangata Moana in Major Decisions. Preparation grants the vacant kingdom, vassalizes independent AI island counts and dukes with their realms, raises low Tribal or Crown Authority and grants prestige and piety. It leaves the normal requirements and once-per-campaign check in place.

To test combat, raise the Reef Test Force and sail it to another island. Simulate an Outrigger Landing applies the modifier directly for comparison. Grant Test Resources and Adopt Pohnpeian Culture and Rites let you test normal recruitment. Restore the Five Island Holy Sites affects counties and AI holders even outside your realm. Complete Nan Madol replaces any Great District there, so skip that shortcut when testing the full unification sequence.
