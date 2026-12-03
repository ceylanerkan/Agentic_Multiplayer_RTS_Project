# Game Rules and Strategy Notes

Each `##` section is one retrieval chunk. The id in brackets is its `source_id`.

## [rule_starting_state_v1] Starting state
Each player starts with 1 Town Center, 3 Villagers, 200 wood, 200 food and 100 gold. Starting population is 3 out of a capacity of 5 (provided by the Town Center).

## [rule_population_v1] Population
Every unit costs 1 population. Population capacity is the sum of 5 from the Town Center and 5 from each completed House, up to a hard maximum of 50. A unit cannot be queued for training if it would exceed the current capacity.

## [rule_resources_v1] Resources and gathering
There are three resources: wood (from trees), food (from berry bushes) and gold (from gold mines). A Villager gathers 0.6 resource per second, carries at most 10, and must walk back to a Town Center to deposit. Resources are only added to the player's stockpile when deposited. Resource nodes are finite and disappear when empty. Trees, berry bushes and gold mines hold 200 each; fish shoals in the sea hold 250 food. Only Fishing Boats gather fish, at the same speed, and bring it to a Dock.

## [rule_building_prereqs_v1] Building and training prerequisites
Barracks, Blacksmith and Dock have no prerequisites. Stable requires Age II. Villagers are trained at the Town Center. Spearman, Archer and Scout are trained at the Barracks. Cavalry is trained at the Stable. Catapults are built at the Blacksmith and require Age II. Fishing Boats and Raider Boats are trained at the Dock; Warships are trained at the Dock and require Age II. Age II requires a completed Barracks. Fletching requires a Blacksmith and Age II. A building must be fully constructed before it can train or research. Buildings can be placed anywhere on land where the ground is free, except in the enemy base; a Dock only on the shore. Walls and Gates have no prerequisites; only the player can place them (the AI commander cannot plan them). Walls stop everybody, a Gate lets only its owner pass.

## [rule_production_queue_v1] Training queues and the strongest unit
Each building has its own queue of at most 5 jobs (units or technologies), and its jobs run one after another; every unit has its own training time (e.g. Spearman 14 s, Warship 30 s). The fastest way to train many units is to have more than one building of that kind, because their queues run at the same time. An approved TRAIN_UNIT plan spreads its units over all of the player's suitable buildings, up to 5 per queue. The game has no single strongest unit: every unit beats some types and loses against others (see the counters), so the best unit depends on what the enemy has. Costs never change during a match; they are the ones in the game data.

## [rule_combat_counters_v1] Combat and counters
Damage per hit = max(1, attack x multiplier - target armor). The multiplier is 1.5 when the attacker counters the target and 0.75 when the target counters the attacker; otherwise 1.0. The land counter triangle is: Spearman beats Cavalry, Cavalry beats Archer, Archer beats Spearman. The naval loop is: Raider Boat beats Warship, Warship beats Archer, Archer beats Raider Boat. Raider Boat also beats Fishing Boat. Cavalry beats Catapult and Catapult beats Warship. Cavalry also deal 1.5x damage to Villagers, and Warships deal 1.5x damage to Villagers. Catapults deal 3x damage to buildings. Scouts have no counter bonus. Units automatically attack enemies that come into range while idle (Villagers never start fights).

## [rule_win_condition_v1] Win condition
A player wins when the opponent's Town Center is destroyed. The Town Center cannot be rebuilt. There is no other victory condition.

## [rule_fog_of_war_v1] Fog of war
Each player only sees the area within the line of sight of their own units and buildings. Enemy units and buildings outside that area are hidden. The AI Strategic Commander only receives what the player can currently see; it cannot know the opponent's resources, hidden army or unexplored base.

## [rule_map_zones_v1] Map zones
The map is divided into named zones used for commands and reports. Land zones: P1Base, P2Base, NorthGate, SouthField, EastForest, WestMine and Center. Water zones: P1Harbor, P2Harbor and OpenSea, a sea along the north edge of the map. NorthGate and SouthField are the main land paths between the two bases. Both halves of the map have the same resources, mirrored: each base has two groves, berry bushes and two gold mines near the Town Center; WestMine and EastForest each have four gold mines and a forest; Center has two contested gold mines, SouthField berry bushes and trees, NorthGate a few trees. Fish shoals lie in both harbors and in OpenSea. P1Harbor and P2Harbor lie next to each player's base; OpenSea lies between them and borders the NorthGate path. A river flows from OpenSea through NorthGate, Center and SouthField to the south edge and divides the map in two.

## [rule_naval_v1] Land, water and naval combat
Every unit belongs to either land (Villager, Spearman, Archer, Cavalry, Scout, Catapult) or water (Fishing Boat, Raider Boat, Warship). Land units cannot enter water zones and ships cannot enter land zones, except for the river: ships can sail up it and land units can wade through it, and in the river land units and ships can attack each other even in melee. Nothing can be built in the river. Melee units (range 1 or less) can only attack targets in their own domain; ranged units (Archer, Catapult, Warship) can shoot across the shoreline at any target within range. A Dock stands on the coast and can be attacked from both land and water. Ships are trained at a Dock, which must be built on the shore of the player's own base or of NorthGate.

## [strategy_early_economy_v1] Early economy strategy
In the first minutes, keep the Town Center training Villagers and build a House before reaching the population cap. A balanced opening puts about half of the Villagers on food, a third on wood and the rest on gold. Build a Barracks early; it is needed both for defence and for Age II.

## [strategy_defend_cavalry_v1] Defending against cavalry
Spearmen are the most cost-efficient answer to Cavalry and cost no gold, so training them does not delay gold-based upgrades such as Iron Weapons or Age II. Keep Archers behind Spearmen when Cavalry attack. Move Villagers away from the raided zone if the army is not yet in position.

## [strategy_defend_archers_v1] Defending against archers
Archers beat Spearmen. Answer massed Archers with Cavalry (requires Age II and a Stable) or with your own Archers. Avoid sending Spearmen alone against Archers.

## [strategy_scouting_v1] Scouting
Under fog of war you only know what your units can see. Before committing to an attack or an expensive technology, send a Scout to NorthGate, Center or the enemy side to see the opponent's army. When little or no enemy information is visible, plans should be cautious, and scouting is usually the best first step.

## [strategy_naval_v1] Using the sea
Warships in OpenSea can shoot units on the NorthGate path and buildings near the coast, so a player who controls the sea can make NorthGate dangerous to cross. Answer enemy Warships with Raider Boats, which board and beat them, or with Catapults on the shore. Answer enemy Raider Boats with Archers on the shore. Fishing Boats earn food from the shoals without using land; Raider Boats sink enemy Fishing Boats and protect your own. A Dock is cheap, but warships cost wood and gold that would otherwise go to the land army.

## [strategy_tech_timing_v1] When to research technology
Research Iron Weapons when you have, or are about to have, at least 6 military units; with a tiny army it is poor value. Advance to Age II when your economy can spare 400 food and 100 gold without leaving you defenceless. Horse Collar is worth researching early if 4 or more Villagers gather food.
