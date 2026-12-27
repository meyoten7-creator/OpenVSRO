# OPENVSRO — MASTER AGENT SPECIFICATION
## Full Native AI Players, Autonomous Gameplay, Feature Catalog, Standalone CPM, GM UI, Database & PK2 Audit

**Target:** OpenVSRO / Silkroad Online **vSRO 1.188 only**.

This master document combines the complete original AI Players and gameplay requirements with the additive requirements for the standalone `OpenVSRO.ControlPanel.exe`, native in-game GM UI, additional gameplay features, full vSRO `.bak` database forensic audit, and complete PK2/client-resource forensic audit.

**Preservation rule:** The original specification is retained in full below. The additive requirements are appended in full. No feature, phase, test, deliverable, constraint, or implementation rule has been intentionally shortened or removed. Where the addendum explicitly clarifies an ambiguous or conflicting management/audit requirement, follow the addendum's authoritative decision while retaining the original requirement wherever compatible.

**Authoritative management split:** `OpenVSRO.ControlPanel.exe` is the standalone CPM for feature administration; the original `sro_client` contains the native player UI and in-game GM action panel; the GameServer owns authoritative runtime behavior. SMC is not a management dependency for these features.

---

# PART 1 — ORIGINAL FULL AI PLAYERS & GAMEPLAY REQUIREMENTS

# OPENVSRO — FULL NATIVE AI PLAYERS & AUTONOMOUS GAMEPLAY SYSTEM
## NycterMoon-Level Gameplay Requirements — vSRO 1.188

You are authorized to design, implement, integrate, build and test a complete native AI Players ecosystem inside the existing OpenVSRO project.

This is a real gameplay implementation task, not a research-only task and not a request to build another external bot application.

The objective is to create an autonomous living population of Silkroad characters that actually play the game using the real OpenVSRO gameplay systems.

The intended player experience should be comparable in functionality to the publicly advertised NycterMoon SRO AI Players, Offline AutoBot, Intelligent Party System, Mercenaries, Personal AI Taxi, Dynamic Economy and In-Game Alt Manager.

Reference:
https://sro.gg/en/server/nyctermoon-sro-120-cap-eu-ch-1x-pve-cloud-offline-bot-ai-players-in-game-alt-manager

Important: Reproduce the observable gameplay capabilities as independent OpenVSRO implementations. Do not claim knowledge of or copy NycterMoon's private implementation.

---

# 1. ABSOLUTE PROJECT TARGET

The actual target is:

**Silkroad Online vSRO 1.188.**

Do not target vSRO 1.274, iSRO 1.322 or another version.

All implementations must use the actual OpenVSRO 1.188:

- GameServer source.
- ShardManager and related server services.
- Original sro_client source.
- Original vSRO 1.188 gameplay rules.
- Original vSRO 1.188 Media.pk2 and game resources.
- Actual SQL Server database schema and stored procedures.
- Actual character, inventory, skill, mastery, party, guild, job, monster and world systems.
- Existing packet protocol and client/server architecture.

Do not import another emulator's protocol, character model, database schema or game rules without proving compatibility.

Read the complete root AGENT.md before modifying anything. Follow its native architecture, source coding conventions, database safety requirements and implementation rules.

The latest explicit project decisions take precedence over outdated instructions.

# 2. THE ACTUAL OBJECTIVE

Build five connected systems:

1. Autonomous AI Population — server-controlled AI characters that live and play in the world.
2. AI Party and Mercenary System — intelligent companions with real cooperative gameplay roles.
3. Player AutoBot and Cloud Offline Bot — real player characters can continue playing through server-side automation.
4. AI Economy and Job System — AI characters participate in actual Silkroad economic and job activities.
5. Native AI Management — original sro_client UI and standalone OpenVSRO Control Management Panel.

All five systems must share the same real gameplay implementation.

Do not build separate fake gameplay simulations that only appear in a UI.

# 3. STRICT NATIVE SERVER-SIDE ARCHITECTURE

The AI system must run natively inside the existing OpenVSRO server architecture.

Requirements:

- Use the actual GameServer world and gameplay services.
- Use the existing world tick and zone architecture.
- Use existing monster, skill, character, inventory, movement, combat and party logic.
- Use the actual vSRO 1.188 navigation and game resources.
- Add AI-specific server services and state management where necessary.
- Use the existing job system and thread ownership rules.
- Preserve authoritative server validation.
- Persist actual gameplay progression.
- Maintain correct entity visibility and replication to real players.

AI Players must not require a separate sro_client.exe process for every character.

Prohibited architecture:

- DLL injection.
- Detours.
- Memory hooks.
- Runtime memory patching.
- DevKit.
- External paid-filter runtime.
- Packet proxy automation.
- Fake client sessions.
- Fake network clients pretending to be real gameplay actors.
- Direct SQL manipulation as the primary gameplay engine.
- AI bots implemented only as decorative NPCs.
- AI logic that bypasses game rules by directly setting character positions, skills, gold, inventory or experience.

Do not create an ordinary NPC and call it an AI Player.

An AI Player must be a fully integrated autonomous world actor capable of using the actual gameplay services.

## 3.1 AI Character Architecture

First inspect the current OpenVSRO Character, Player, Entity, Monster, COS and World implementations.

Design a native AI character runtime that safely represents:

- Persistent character identity.
- Character attributes and level.
- HP and MP.
- Experience and skill points.
- Skills and masteries.
- Inventory and equipment.
- Position and movement.
- Combat state.
- Party membership.
- Guild membership.
- Job identity.
- Current AI task.
- Current target.
- Current destination.
- Personality and behavior profile.
- Progression history.
- AI runtime state.
- Save and recovery information.

An AI actor must use the same authoritative gameplay rules as human players.

Share gameplay services where possible instead of duplicating the entire player implementation.

Do not create invalid Player sessions merely to reuse player code.

If existing gameplay logic is tightly coupled to a real network session, identify the coupling and introduce the smallest safe abstraction required to support server-owned AI actors.

The AI actor must be visible to actual players, appear correctly on the map, move using valid world movement, participate in combat and interact with other real gameplay entities.

# 4. AUTONOMOUS AI POPULATION SYSTEM

Build an AI Population Manager that controls the entire autonomous character population.

Administrators must be able to create and configure populations containing multiple character profiles.

Each AI character must have:

- Unique persistent identity.
- Character name.
- Race and gender.
- Level and progression profile.
- Build and mastery configuration.
- Equipment configuration.
- Personality.
- Combat profile.
- Hunting preferences.
- Party preferences.
- Job preferences.
- Economy behavior.
- Activity schedule.
- Home city.
- Preferred training regions.
- Difficulty and intelligence settings.

## 4.1 Population Management

Implement:

- Create AI character.
- Delete AI character safely.
- Enable and disable.
- Start and stop.
- Pause and resume.
- Assign behavior profile.
- Assign a training area.
- Assign a party role.
- Assign guild and job behavior.
- Set preferred activity hours.
- Set AI population limits.
- Set activity schedules.
- Track current status.
- Track current location.
- Track current task.
- Recover characters after server restart.
- Recover characters after unexpected shutdown.
- Prevent duplicate activation of one AI character.

Support population groups such as:

- Town population.
- Training population.
- Solo hunters.
- Party farmers.
- Trader caravans.
- Hunter escorts.
- Thief groups.
- Guild AI members.
- Event participants.
- Mercenaries.
- Taxi characters.

Do not spawn all AI characters in one location.

Population distribution must be configurable by region, level, activity and server capacity.

## 4.2 Living World Behavior

AI Players must behave like actual Silkroad players.

Examples:

- Walk around cities.
- Visit NPCs.
- Travel between regions.
- Search for monsters.
- Form parties.
- Join parties.
- Hunt monsters.
- Collect drops.
- Return to towns.
- Buy supplies.
- Repair equipment.
- Sell unwanted equipment.
- Learn skills.
- Improve builds.
- Change training regions.
- Participate in events.
- Interact with guild members.
- Participate in the Job System.

Provide different behavior profiles so the entire population does not act identically.

The objective is to produce a believable, continuously active Silkroad world.

# 5. AI DECISION ENGINE

Create a reusable AI Decision Engine.

Use an architecture appropriate to the existing C++ source, such as:

- Hierarchical state machines.
- Behavior trees.
- Goal-oriented action planning.
- Utility-based decision selection.
- Deterministic task scheduling.

Do not use expensive machine-learning inference for every AI decision tick.

The system should use a hybrid approach:

- Deterministic gameplay logic.
- Behavior profiles.
- Utility scoring.
- State machines.
- Event-driven decisions.
- Optional higher-level planning outside critical world ticks.

Each AI must understand its current state and choose appropriate actions.

Required AI states include:

- Idle.
- Spawn.
- Loading.
- Traveling.
- Searching.
- Hunting.
- Selecting target.
- Attacking.
- Casting skill.
- Buffing.
- Healing.
- Protecting party.
- Following.
- Regrouping.
- Looting.
- Inventory management.
- Returning to town.
- Repairing.
- Buying supplies.
- Selling.
- Storage operations.
- Equipment upgrade.
- Skill progression.
- Questing.
- Job activity.
- Trading.
- Recovering from death.
- Waiting for party.
- Event participation.
- Stuck recovery.
- Shutdown and saving.

Implement state transitions with explicit entry conditions, exit conditions, timeouts and failure recovery.

Avoid infinite loops, repetitive actions and characters that remain stuck indefinitely.

# 6. COMBAT AI SYSTEM

Build a complete combat AI that uses actual OpenVSRO combat rules.

## 6.1 Target Selection

AI Players must:

- Find valid monsters.
- Evaluate target level and difficulty.
- Choose reachable targets.
- Calculate target priority.
- Avoid irrelevant or blocked targets.
- Avoid targets outside the configured hunting area.
- Avoid targets owned by incompatible party rules.
- Prioritize dangerous targets when appropriate.
- Change targets when the current target becomes invalid.
- Avoid repeatedly attacking unreachable targets.
- Support Unique hunting profiles.

Target selection must use the server's authoritative world state.

## 6.2 Skill Intelligence

Implement:

- Skill rotation.
- Skill cooldown tracking.
- MP management.
- Skill range validation.
- Weapon requirement validation.
- Buff management.
- Imbue management.
- Passive skill awareness.
- Attack skill priorities.
- AoE decisions.
- Emergency skills.
- Defense skills.
- Healing skills.
- Party buffs.
- Resurrection skills.
- Berserk decisions.

Different builds must use different combat strategies.

Examples:

- Chinese Blade/Shield.
- Chinese Spear.
- Chinese Bow.
- European Warrior.
- European Rogue.
- Wizard.
- Warlock.
- Cleric.
- Bard.
- Other valid vSRO 1.188 builds supported by the actual source and game data.

Do not hardcode skill IDs from another Silkroad version.

Read the actual reference data and learned skills for each AI character.

## 6.3 Combat Awareness

AI Players must:

- Monitor their HP and MP.
- Monitor party HP.
- Protect vulnerable teammates.
- Avoid excessive mob pulls.
- Recognize dangerous enemies.
- Avoid continuing a fight when survival is unlikely.
- Use healing at appropriate thresholds.
- Use buffs before combat.
- Handle skill failure.
- Handle target death.
- Handle movement failure.
- Recover from combat interruptions.

# 7. AUTONOMOUS PROGRESSION: LEVEL 1 TO SERVER CAP

AI Players must progress naturally through the actual OpenVSRO leveling system.

Do not hardcode NycterMoon's level 120.

Use the actual OpenVSRO server level cap and configuration.

Implement:

- Experience gain.
- Skill point gain.
- Level-up.
- Stat allocation.
- Mastery progression.
- Skill learning.
- Skill build selection.
- Equipment progression.
- Inventory growth.
- Hunting zone selection.
- Training area selection.
- Monster difficulty evaluation.
- Progression milestones.
- Resource management.

AI characters must choose training locations based on:

- Character level.
- Monster level.
- Race and build.
- Combat efficiency.
- Survival probability.
- Travel distance.
- Drop value.
- Party composition.
- Available population.
- Server economy.
- Region restrictions.

Implement profile-driven build strategies.

Examples:

- Solo farming.
- Party farming.
- Fast leveling.
- SP farming.
- Gold farming.
- Equipment hunting.
- Quest progression.
- Unique hunting.

Progression must use the real game rewards and rules.

No fake XP, fake SP or direct level manipulation to simulate progress.

# 8. GEAR, INVENTORY AND LOOT INTELLIGENCE

AI Players must have actual inventory and equipment.

Implement:

- Item drop collection.
- Loot filters.
- Equipment classification.
- Equipment comparison.
- Automatic equipment upgrades.
- Degree awareness.
- Item requirement validation.
- Plus and blue attribute evaluation.
- SOX evaluation.
- Weapon and armor compatibility.
- Inventory capacity management.
- Stack management.
- Item selling.
- Item storage.
- Alchemy planning.
- Resource collection.

The AI must understand whether an item is useful for its current build.

Define equipment scoring based on actual game attributes and character requirements.

Do not make every AI equip the same item regardless of class.

Do not create free items or bypass the actual item allocator.

Use the native inventory and item allocation paths.

# 9. TOWN AND SUPPLY AUTOMATION

Build a complete Town Routine system.

AI Players must recognize when they need to return to town.

Conditions include:

- Low HP or MP supplies.
- Low inventory space.
- Equipment durability.
- Required ammunition.
- Missing consumables.
- Unsuitable equipment.
- Excess unwanted items.
- Storage needs.
- Party regrouping.
- Quest requirements.

Implement NPC interactions for:

- Buying potions.
- Buying ammunition.
- Repairing equipment.
- Selling unwanted items.
- Managing storage.
- Buying required equipment.
- Learning available skills.
- Other supported NPC services.

The AI must calculate which supplies are required and avoid unnecessary travel.

A Town Routine must return the character to its correct previous task or training region when finished.

# 10. INTELLIGENT AI PARTY SYSTEM

This is a mandatory core feature.

AI Players must form and participate in real Silkroad parties.

Support the actual party limits and rules of vSRO 1.188.

Implement role-based cooperation:

## Tank

- Initiates combat.
- Controls enemy engagement.
- Protects fragile teammates.
- Maintains appropriate threat.
- Avoids pulling excessive monsters.

## Off-Tank

- Assists the tank.
- Engages additional enemies.
- Protects the group.
- Supports emergency target changes.

## Healer

- Monitors all party members.
- Heals damaged members.
- Prioritizes low-health members.
- Resurrects fallen members when permitted.
- Maintains healing resources.
- Avoids unsafe positioning.

## Support

- Buffs the party.
- Maintains relevant support effects.
- Helps manage party survival.
- Assists the healer.

## DPS

- Selects targets coordinated with the party.
- Uses appropriate skills.
- Avoids uncontrolled target switching.
- Maximizes useful damage while respecting party survival.

## Party Intelligence

Implement:

- Automatic party creation.
- Automatic party recruitment.
- Party role composition.
- Party matching.
- Party leader selection.
- Follow and regroup.
- Formation-aware movement.
- Shared hunting objectives.
- Target coordination.
- Buff coordination.
- Healing coordination.
- Resurrection coordination.
- Party recovery after death.
- Member replacement.
- Disconnection handling.
- Party dissolution and reformation.

AI Players must not simply attack independently while being members of the same party.

They must cooperate.

Implement a party coordinator that tracks group state, objectives and member health.

Support mixed parties containing real players and autonomous AI characters.

# 11. AI MERCENARY SYSTEM

Build a real hireable AI Mercenary system.

Players must be able to hire AI companions using in-game Gold.

A mercenary must have:

- Persistent identity.
- Hire owner.
- Contract ID.
- Role.
- Level profile.
- Build.
- Equipment.
- Contract start time.
- Contract end time.
- Payment schedule.
- Current location.
- Current health and mana.
- Current task.
- Contract status.

Required roles:

- Tank.
- Off-Tank.
- Healer.
- Support.
- DPS.
- Specialized farming roles.

Implement:

- Hire mercenary.
- Set role.
- Set duration.
- Set hourly price.
- Pay and renew.
- Recall mercenary.
- Follow owner.
- Move to owner.
- Join owner party.
- Leave party safely.
- Stay.
- Resume following.
- Protect owner.
- Assist owner in combat.
- Return on owner command.
- Dismiss contract.
- Contract expiration.
- Payment failure handling.
- Death and recovery.
- Server restart recovery.

Use the actual Gold transaction system.

No duplicate payments and no lost Gold on interrupted contracts.

Players must never control another player's mercenary unless the ownership or party rules explicitly allow it.

# 12. PERSONAL AI TAXI SYSTEM

Build a Personal AI Taxi service.

A player must be able to hire a specialized high-level AI character for assistance.

The Taxi character must:

- Be independently configured.
- Have an appropriate combat build.
- Follow the hiring player.
- Reach the player's location.
- Fight monsters within authorized rules.
- Assist with progression.
- Use appropriate party and combat services.
- Manage its own resources.
- Stop when its contract ends.

Taxi must respect level, zone, party and game restrictions.

The service must use in-game Gold contracts and safe billing.

Do not allow a Taxi to generate unlimited progression or bypass intended XP and SP sharing rules.

# 13. NATIVE AUTOBOT FOR REAL PLAYER CHARACTERS

This is another mandatory core feature.

Allow an account owner to enable autonomous gameplay for an eligible character.

The same character must be able to switch between:

- Manual player control.
- Server-side AI control.

Implement:

- Start AutoBot.
- Stop AutoBot.
- Pause.
- Resume.
- Select automatic training area.
- Select current position and radius.
- Configure skills.
- Configure buffs.
- Configure loot filters.
- Configure protection.
- Configure party cooperation.
- Configure town routines.
- Configure equipment management.
- Configure leveling behavior.
- Configure return behavior.

When the real client disconnects, the server must retain the authorized AI control state.

When the player logs in again:

- Restore the character state.
- Stop autonomous actions safely.
- Transfer control to the human player.
- Avoid duplicate character ownership.
- Prevent simultaneous manual and autonomous commands.

The player must never have two active runtime controllers operating the same character.

# 14. CLOUD OFFLINE AUTOBOT

Implement server-side offline automation.

The user's PC and sro_client must not need to remain running.

The system must support:

- Start from the in-game manager.
- Start from the Control Management Panel.
- Start through an authenticated remote management interface if provided by the existing platform.
- Stop remotely.
- Pause remotely.
- Change profile remotely.
- View current status.
- View current location.
- View level and progression.
- View kills, EXP, SP and Gold per hour.
- View item pickups.
- View potion usage.
- View equipment durability.
- View inventory capacity.
- View party status.
- View errors and alerts.

The offline character must operate through the native server gameplay services.

Do not simulate progress by directly modifying SQL values.

Implement controlled simulation scheduling for inactive or offline periods where appropriate.

Define exactly which interactions require a live World actor and which can be processed through safe server-side scheduled tasks.

Do not allow offline progression to bypass the same combat, rewards, drop, economy and anti-abuse rules.

# 15. PLAYER CHARACTER / ALT MANAGER

Create a native multi-character management system.

Requirements:

- List all eligible characters owned by the authenticated account.
- Show level, race, class, build and status.
- Show online, offline, farming, paused or contract state.
- Select a character.
- Summon an alternate character where allowed.
- Switch between eligible characters safely.
- Start and stop AutoBot.
- Configure character-specific profiles.
- View current location.
- View inventory summary.
- View skills and masteries.
- View progression statistics.
- View mercenary contracts.
- View party membership.

Support cross-character item transfers only if they are allowed by the server's actual rules.

Cross-character transfers must use safe server-owned transactions and item allocation paths.

Prevent:

- Item duplication.
- Gold duplication.
- Lost inventory entries.
- Concurrent transfers.
- Transfer while the source character is being modified by another operation.
- Unauthorized transfers across accounts.

# 16. AI LIVING ECONOMY

Build a complete AI Economy ecosystem.

AI characters must participate in the same economy as human players.

Implement:

- Monster farming.
- Gold collection.
- Equipment collection.
- Resource collection.
- Item valuation.
- Equipment upgrade purchasing.
- Unwanted item selling.
- NPC selling.
- Player-to-player trading.
- AI-to-AI trading.
- Stall creation.
- Stall browsing.
- Stall purchasing.
- Market demand evaluation.
- Supply tracking.
- Price evaluation.
- Trading schedules.
- Inventory optimization.

AI stalls must use real OpenVSRO stall and trading logic.

AI buyers must validate available Gold and item availability.

AI sellers must validate ownership and quantity.

Implement supply and demand intelligence without creating economic inflation.

## 16.1 Economy Director

Create a population-level Economy Director.

It should monitor:

- Gold generated by AI.
- Gold consumed by AI.
- Item supply.
- Item demand.
- Average prices.
- Market activity.
- Item scarcity.
- NPC purchases and sales.
- AI market concentration.
- Human player activity.

Provide configurable economic safety limits.

Do not create free items or Gold to make the economy look populated.

All AI economic activity must be accounted for in logs and statistics.

# 17. CLASSIC JOB SYSTEM AI

AI Players must participate in the actual vSRO 1.188 Trader / Hunter / Thief system.

Implement:

## Trader AI

- Purchase trade goods.
- Select routes.
- Prepare transport.
- Travel between cities.
- Manage caravan state.
- Handle interruptions.
- Complete authorized deliveries.
- Receive actual rewards.

## Hunter AI

- Escort traders.
- Detect threats.
- Protect the caravan.
- Assist during attacks.
- Coordinate with other hunters.
- Return to assigned routes.

## Thief AI

- Find eligible trade targets.
- Plan interception.
- Attack according to server rules.
- Handle job restrictions.
- Collect legitimate stolen goods.
- Escape and return safely.

Implement:

- Job role selection.
- Job suitability.
- Group formation.
- Route selection.
- Escort coordination.
- Thief detection.
- Job PvP.
- Job rewards.
- Job cooldowns.
- Job failure recovery.

Use original vSRO 1.188 rules and actual game data.

Do not invent new Job rules based on another server's version.

# 18. GUILD, SOCIAL AND WORLD PARTICIPATION

AI Players should be able to participate in supported social systems.

Implement where compatible:

- Guild membership.
- Guild roles.
- Guild contribution.
- Guild chat.
- Guild activities.
- Union participation.
- Academy membership.
- Academy mentoring.
- Friend interactions.
- Party matching.
- Trading.
- Chat behavior.
- Notices and events.

AI personalities should create different social behavior.

Examples:

- Solo player.
- Social player.
- Party-focused player.
- Merchant.
- Hunter.
- Competitive player.
- Guild-focused player.
- Casual explorer.

Do not make every AI character produce identical chat messages or repetitive behavior.

Chat must be configurable, rate-limited and safe.

# 19. QUEST AND PROGRESSION INTELLIGENCE

Where quests are supported by the actual OpenVSRO implementation, implement AI quest behavior.

The AI must:

- Select an eligible quest.
- Understand prerequisites.
- Travel to required NPCs.
- Find valid targets.
- Collect required items.
- Track objective progress.
- Turn in completed quests.
- Claim legitimate rewards.
- Resume after interruption.

Do not mark quests complete by changing database counters directly.

AI quest execution must use the same server rules as real players.

# 20. UNIQUE HUNTING AND EVENTS

AI Players must participate in supported world events where appropriate.

Examples:

- Unique hunting.
- Capture the Flag.
- Battle Arena.
- Fortress War.
- Job-related activities.
- Supported dungeons.
- Seasonal and scheduled events.

Implement event-specific AI profiles.

For example:

- Tank AI protects party members during unique fights.
- Healer AI prioritizes survival.
- DPS AI coordinates attacks.
- Event AI follows registration and participation rules.
- Job AI uses authorized job routes and objectives.

The AI must not bypass registration, team assignment, event eligibility or reward restrictions.

Only implement events confirmed to exist in the actual OpenVSRO 1.188 source or explicitly added as approved new systems.

# 21. ADVANCED AI PERSONALITIES

Create a personality and behavior profile system.

Each profile should define:

- Aggression.
- Risk tolerance.
- Target preferences.
- Preferred play style.
- Combat pacing.
- Party preferences.
- Loot priorities.
- Trading preferences.
- Travel preferences.
- Activity schedule.
- Social behavior.
- Recovery strategy.

Examples:

- Aggressive Farmer.
- Defensive Farmer.
- Support Healer.
- Unique Hunter.
- Solo Explorer.
- Party Specialist.
- Merchant.
- Trader.
- Hunter.
- Thief.
- Casual Town Player.

Profiles must affect real decisions.

Do not implement personality as cosmetic text only.

# 22. NAVIGATION AND MOVEMENT ACCURACY

Movement quality is critical.

AI Players must understand the actual vSRO 1.188 game world.

Use available native navigation and the original game navigation resources.

Implement and validate:

- Pathfinding.
- Navigation region transitions.
- Terrain collision.
- Obstacles.
- Bridges.
- Walls.
- Buildings.
- Stairs and elevation.
- Teleport links.
- NPC approach positions.
- Monster reachability.
- Training area boundaries.
- Party following.
- Return routes.
- Stuck detection.
- Path recalculation.

The server must be the authority for movement.

The AI must not select targets it cannot reach.

Add reproducible tests for real navigation cases.

Measure route success across the game regions supported by the project.

# 23. CONTROL MANAGEMENT PANEL INTEGRATION

The AI ecosystem must be fully manageable from the standalone:

`OpenVSRO.ControlPanel.exe`

Do not place AI administration inside SMC.

Create a complete AI Management section.

## AI Dashboard

Show:

- Total AI characters.
- Active AI.
- Offline AI.
- Farming AI.
- Party AI.
- Mercenaries.
- Taxi characters.
- Offline AutoBots.
- AI server load.
- Current AI population.
- Population distribution.
- Errors and alerts.

## AI Population Manager

Provide:

- Create character.
- Configure character.
- Start.
- Stop.
- Pause.
- Resume.
- Delete safely.
- Assign region.
- Assign profile.
- Assign party role.
- Assign activity schedule.
- Assign guild.
- Assign job role.

## AI Behavior Editor

Provide settings for:

- Combat.
- Skills.
- Buffs.
- Protection.
- Movement.
- Training areas.
- Hunting.
- Loot filters.
- Town routines.
- Equipment.
- Economy.
- Party behavior.
- Job behavior.
- Social behavior.

## Mercenary and Taxi Manager

Provide:

- Contract list.
- Hire status.
- Owner.
- Role.
- Level.
- Price.
- Payment status.
- Remaining time.
- Location.
- Current behavior.
- Stop and recall commands.

## AI Economy Dashboard

Provide:

- AI Gold generation.
- AI Gold spending.
- Item generation.
- Market purchases.
- Market sales.
- Price trends.
- AI supply and demand.
- Economy safety limits.

## AI Scheduler

Administrators must be able to configure:

- Population start times.
- Population stop times.
- Farming schedules.
- Event schedules.
- Region distribution.
- AI caps.
- Automatic recovery.
- Maintenance windows.

Every control must call a real native backend operation.

No fake buttons or UI-only status changes.

# 24. ORIGINAL sro_client IN-GAME AI MANAGER
loction of dxsdk lib needed to build and compile all client E:\OpenVSRO-backups\OpenVSRO\ThirdParty\dxsdk

Implement a native AI Manager inside the original `sro_client`.

Use the existing native Silkroad client UI architecture.

Do not use:

- ImGui in the production client.
- External overlay.
- DevKit.
- Injected DLL.
- External bot UI.

Build actual native UI windows and controls using the existing client architecture.

The in-game manager should contain:

## Character Manager

- Character list.
- Character level.
- Current status.
- Current location.
- Summon.
- Switch.
- Start AutoBot.
- Stop AutoBot.
- Pause and Resume.

## AI Players Browser

- AI character discovery.
- AI level.
- AI role.
- AI location.
- AI party.
- Hireable status.
- Mercenary availability.
- Taxi availability.

## Party Manager

- AI party members.
- Role display.
- Party composition.
- Health and mana status.
- Follow.
- Regroup.
- Mercenary commands.

## AutoBot Configuration

- Training area.
- Hunting radius.
- Skill setup.
- Buff setup.
- Protection.
- Loot filter.
- Town routine.
- Return conditions.

## AI Statistics

- EXP per hour.
- SP per hour.
- Gold per hour.
- Kills.
- Item pickups.
- Potion usage.
- Durability.
- Mercenary cost.
- Time active.

## Map Monitoring

Display AI character locations and movement where the existing native UI can support them.

All displayed data must come from real server state.

Implement the necessary native protocol messages in the existing OpenVSRO protocol.

Validate every request on the server.

# 25. DATABASE AND PERSISTENCE

Inspect the actual existing SQL Server database schemas before designing migrations.

Use the actual project database names and conventions.

Do not assume PostgreSQL from another emulator.

Build additive, versioned and reversible migrations.

Design the AI persistence model for:

- AI profiles.
- AI characters.
- AI runtime state.
- AI behavior configuration.
- AI tasks.
- AI history.
- AI population groups.
- AI schedules.
- AI party roles.
- AI contracts.
- AI payment history.
- AI Taxi contracts.
- AI Economy records.
- AI marketplace activity.
- AI AutoBot state.
- AI control ownership.
- AI event participation.
- AI statistics.
- AI operation logs.

Do not duplicate the original character data unnecessarily.

Reuse existing character, inventory, skill, mastery, account and party tables when appropriate.

Create new AI-specific tables only when required.

All database modifications must use safe transactions and parameterized queries.

Do not modify active production databases during development.

# 26. SECURITY, OWNERSHIP AND ANTI-ABUSE

This system introduces powerful server-side gameplay automation.

Implement strict controls.

Requirements:

- AI ownership validation.
- Account ownership validation.
- Mercenary ownership.
- Contract validation.
- Command authorization.
- Rate limits.
- Operation idempotency.
- Duplicate action prevention.
- Gold transaction safety.
- Item ownership safety.
- Inventory concurrency protection.
- Character control locking.
- AI task recovery.
- Safe server restart.
- Audit logs.
- Abuse detection.

A human player and an AI controller must never control the same character concurrently.

Prevent:

- Duplicate item pickup.
- Duplicate Gold payments.
- Duplicate rewards.
- Infinite healing.
- Infinite movement.
- Infinite attack loops.
- Unlimited resource generation.
- Duplicate AI characters.
- Unauthorized character summoning.
- Unauthorized item transfers.
- AI operation after ownership is revoked.

AI actions must use the same game restrictions and reward policies as real players.

# 27. PERFORMANCE AND SCALABILITY

The AI system must be designed for a real production server.

Do not allocate a separate thread for each AI character.

Do not update every AI character at maximum frequency when it is unnecessary.

Use:

- Existing JobSystem.
- Zone-based world processing.
- Shared spatial queries.
- Event-driven state changes.
- Adaptive AI decision frequency.
- Batching where safe.
- Data-oriented structures for hot paths.
- Efficient pathfinding caches.
- Shared immutable reference data.
- Bounded task queues.
- Performance profiling.

Separate:

1. Real-time combat and movement.
2. Lower-frequency strategic decisions.
3. Persistence operations.
4. Economy calculations.
5. Background AI profile evaluation.

Database operations must never block a world tick.

Measure CPU, memory, tick time, zone time, AI decision time and database load.

Define population test profiles and gradually test increasing AI population sizes.

Never claim support for a particular population size until it has been measured on the target hardware.

# 28. REFERENCE REPOSITORIES AND REQUIRED ANALYSIS

Study these references and classify what can be reused conceptually.

## A. NycterMoon SRO

https://sro.gg/en/server/nyctermoon-sro-120-cap-eu-ch-1x-pve-cloud-offline-bot-ai-players-in-game-alt-manager

Use as the user-visible gameplay feature baseline:

- Autonomous AI Players.
- Level progression.
- AI party roles.
- Offline AutoBot.
- Cloud Bot management.
- Mercenaries.
- Personal AI Taxi.
- Dynamic Economy.
- AI stalls.
- Job System.
- In-Game Alt Manager.
- Map monitoring.
- Character statistics.
- Cross-character transfer.

These are advertised capabilities, not a source-code reference.

Do not copy proprietary implementation or assume access to its internal code.

## B. Silkroad Reimagined

https://github.com/Edynu/Silkroad-Reimagined

Study relevant architecture and testing concepts:

- GameServer world.
- Zone ticks.
- Navigation and pathfinding.
- World visibility.
- Spatial grid.
- JobSystem.
- SyntheticCrowd.
- SroBots.
- World performance tests.
- GameServer gameplay modules.

Important: it targets a different client/server architecture and uses its own protocol and database architecture.

Do not copy its protocol or database architecture into OpenVSRO.

Use it as a design and testing reference.

Its AGPL-3.0-or-later license must be respected. Do not incorporate its source code into a closed-source product without resolving license obligations.

## C. ProjectNatanz

https://github.com/halillcam/ProjectNatanz

Study:

- Attack decisions.
- Skill rotations.
- Buffs.
- Protection.
- Target selection.
- Loot filtering.
- Pickup.
- Party commands.
- Town routines.
- State management.
- Combat behavior.

It is a player-assist proxy application, not a native autonomous GameServer player engine.

Do not port its proxy runtime or client packet manipulation into OpenVSRO.

## D. OasisBot

https://github.com/Silkroad-Developer-Community/OasisBot

Study the vSRO 1.188-compatible player automation behaviors:

- Training.
- Movement.
- Navigation.
- Lure.
- Combat bundles.
- Buffing.
- Protection.
- Resurrection.
- Loot filtering.
- Alchemy.
- Trade routes.
- Job automation.
- Quest automation.
- Party automation.
- Scripts.
- Statistics.
- Inventory behavior.

Inspect its complete relevant source and documentation.

Important: OasisBot uses AGPL-3.0. Do not copy or adapt its code into a different licensing model without resolving the legal obligations first.

Do not copy its Loader, Detours, memory patching, proxy or injection mechanisms.

Use its functionality as a behavioral reference and write an independent native implementation.

# 29. REQUIRED IMPLEMENTATION PHASES

Do not start by creating an empty AI dashboard.

Complete the engineering work in the following order.

## Phase A — Existing Source Audit

Inspect the actual current OpenVSRO source.

Identify:

- Character runtime.
- World entity lifecycle.
- GameServer ownership model.
- Movement and navigation.
- Combat and skills.
- Inventory and item allocation.
- Party system.
- Guild system.
- Job system.
- Quest system.
- Monster system.
- COS and Mercenary-related systems.
- NPC interactions.
- Stalls and trading.
- Events.
- Database persistence.
- Current client UI.
- Existing native protocol.
- Existing admin command system.

Identify what already exists and what must be extended.

Do not duplicate existing features unnecessarily.

## Phase B — AI Feature Catalog

Create a complete feature catalog with stable feature IDs.

Every feature must include:

- Description.
- Expected gameplay behavior.
- Existing OpenVSRO status.
- Required server implementation.
- Required client implementation.
- Required protocol changes.
- Required database changes.
- Required Control Panel screens.
- Dependencies.
- Security considerations.
- Performance considerations.
- Acceptance tests.

Use these statuses:

- EXISTS_AND_VERIFIED.
- EXISTS_BUT_INCOMPLETE.
- EXISTS_BUT_BROKEN.
- NOT_IMPLEMENTED.
- REQUIRES_REFERENCE_VERIFICATION.
- NOT_REQUIRED_WITH_JUSTIFICATION.

Do not claim an item is complete because a similarly named class exists.

## Phase C — Architecture and Dependency Matrix

Define the complete dependencies between:

- AI Actor.
- AI Decision Engine.
- Navigation.
- Combat.
- Progression.
- Party.
- Mercenary.
- Taxi.
- AutoBot.
- Economy.
- Job.
- Quest.
- Events.
- GameServer.
- Database.
- Protocol.
- Original Client.
- Control Management Panel.
- Scheduler.
- Logging.
- Tests.

Identify all runtime owners and state transitions.

## Phase D — Core AI Foundation

Implement:

1. Native AI Character Runtime.
2. AI Profile Management.
3. AI State Machine.
4. AI Task Scheduler.
5. AI World Actor Integration.
6. AI Persistence.
7. AI Navigation.
8. AI Combat Integration.
9. AI Recovery.

Build and test this foundation before adding the remaining gameplay systems.

## Phase E — Autonomous Gameplay

Implement:

1. Combat AI.
2. Leveling and SP Progression.
3. Equipment and Loot AI.
4. Town Automation.
5. Party AI.
6. Mercenary System.
7. Taxi System.
8. Job AI.
9. Quest AI.
10. Event Participation.
11. Dynamic Economy.
12. AI Personalities.

## Phase F — Player-Owned Automation

Implement:

1. Character AutoBot.
2. Offline AutoBot.
3. Cloud Management.
4. Alt Manager.
5. Safe Character Switching.
6. Cross-Character Transfer where supported.

## Phase G — User Interfaces

Implement:

- Native original sro_client AI Manager.
- Native protocol integration.
- Standalone Control Management Panel AI Manager.
- Population and role configuration.
- Monitoring.
- Statistics.
- Contracts.
- Logs and alerts.

## Phase H — Build and Testing

Build all affected projects and run the appropriate tests.

Resolve all integration failures.

# 30. MANDATORY TESTING

Tests must verify real gameplay rules, not merely that a function returns success.

## AI Actor Tests

- AI character creation.
- AI character persistence.
- AI spawn.
- AI despawn.
- AI world visibility.
- AI movement.
- AI zone transitions.
- AI recovery.
- Duplicate actor prevention.

## Combat Tests

- Target selection.
- Unreachable target rejection.
- Skill selection.
- Skill cooldowns.
- Buffs.
- MP management.
- HP management.
- Combat interruption.
- Target death.
- AI death and recovery.

## Progression Tests

- EXP gain.
- SP gain.
- Level-up.
- Mastery changes.
- Skill learning.
- Gear requirements.
- Inventory capacity.
- Loot collection.

## Party Tests

- Party creation.
- Role assignment.
- Tank behavior.
- Healer behavior.
- DPS coordination.
- Support buffing.
- Regrouping.
- Resurrection.
- Mixed human and AI party.
- Party member disconnection.

## Mercenary Tests

- Hire.
- Gold deduction.
- Hourly payments.
- Contract expiration.
- Renewal.
- Recall.
- Owner validation.
- Duplicate billing prevention.

## AutoBot Tests

- Enable.
- Disable.
- Disconnect.
- Reconnect.
- Manual control transfer.
- Duplicate controller prevention.
- Server restart recovery.
- Offline persistence.

## Economy Tests

- AI farming rewards.
- Gold accounting.
- Item ownership.
- Market purchases.
- Market sales.
- Stalls.
- Supply and demand constraints.
- No duplicated items.
- No duplicated rewards.
- No unlimited Gold generation.

## Integration Tests

- Real player with AI mercenaries.
- Real player with autonomous AI party.
- AI-only party.
- AI character moving between zones.
- AI character changing training regions.
- AI character returning to town.
- AI character restarting after a server restart.
- Two GameServers participating in shared gameplay where required.
- Control Panel commands reaching the correct server.
- Original client displaying correct AI status.

Run tests using isolated development databases only.

# 31. PERFORMANCE ACCEPTANCE

Create repeatable benchmark scenarios.

Test populations such as:

- 10 AI characters.
- 50 AI characters.
- 100 AI characters.
- 250 AI characters.
- 500 AI characters.
- 1,000 AI characters where hardware and server capacity permit.

Test different workload mixes:

- Idle town population.
- Moving population.
- Farming population.
- Combat-heavy population.
- Multiple parties.
- Mercenary groups.
- Trading population.

Record:

- World tick duration.
- Zone tick duration.
- AI decision duration.
- Navigation cost.
- Combat cost.
- Memory per AI actor.
- Database operations.
- Network replication.
- CPU utilization.
- Dropped or delayed ticks.

Do not increase production population limits without measured results.

Use the SroBots-style load testing concept as a separate testing layer.

Do not confuse synthetic load-testing clients with the actual server-native AI Players system.

# 32. REQUIRED DELIVERABLES

Deliver actual working source code and documentation.

Required:

- Native AI Player Engine.
- AI Population Manager.
- AI Decision Engine.
- Combat AI.
- Navigation and Movement AI.
- Progression AI.
- Equipment and Loot AI.
- Party AI.
- Mercenary System.
- Personal AI Taxi.
- Trader / Hunter / Thief AI.
- AI Economy.
- AutoBot for player characters.
- Cloud Offline Bot.
- Native In-Game Alt Manager.
- Native client AI Manager.
- AI protocol messages.
- SQL migrations.
- Control Panel screens.
- Scheduler integration.
- Logging and audit.
- Automated tests.
- Performance benchmark suite.
- Build and deployment instructions.
- AI feature catalog.
- AI architecture and dependency matrix.

Maintain a feature-by-feature report with:

- Completed.
- Partially completed.
- Blocked.
- Not implemented.
- Verified by test.
- Not yet verified.

# 33. STRICT COMPLETION RULES

Do not:

- Stop after writing a plan.
- Stop after creating database tables.
- Stop after creating an AI dashboard.
- Stop after spawning decorative NPCs.
- Stop after making AI characters walk.
- Stop after making bots attack monsters.
- Implement party roles as labels without real cooperation.
- Implement fake economy interactions.
- Implement offline progress with direct SQL shortcuts.
- Mark features complete without integration tests.
- Claim a population capacity without benchmark evidence.
- Claim NycterMoon feature parity based only on matching names.

A feature is complete only when it works in actual OpenVSRO gameplay and its required client, server, persistence and management integrations are verified.

# 34. START IMPLEMENTATION NOW

Begin immediately.

1. Read the entire AGENT.md.
2. Inspect the actual OpenVSRO 1.188 source.
3. Audit all existing gameplay systems that the AI Engine must use.
4. Build the AI Feature Catalog.
5. Build the AI Dependency Matrix.
6. Design the native AI actor lifecycle and ownership model.
7. Implement the core AI Player Runtime.
8. Integrate combat, navigation and progression.
9. Implement real AI parties, mercenaries, taxi and economy.
10. Implement AutoBot and Offline AutoBot.
11. Implement the original client UI and standalone Control Panel.
12. Build, test and verify every integration.

Continue beyond documentation and planning.

The final objective is a living Silkroad world where autonomous AI characters genuinely play alongside human players, progress from the server's configured starting level to its configured level cap, form intelligent parties, farm, level, collect equipment, trade, join guilds, participate in the Job System and events, work as mercenaries or taxis, and continue operating through server-side offline automation.

**Build a complete native OpenVSRO AI Gameplay Ecosystem — not another external Silkroad bot.**


## CRITICAL IMPLEMENTATION PRIORITY — REAL SERVER-NATIVE AI GAMEPLAY FIRST

This is the most important implementation rule for the entire AI Players project.

**DO NOT start by building the AI Manager UI, Party UI, Alt Manager, or visual management features.** A polished interface without real server-side gameplay is not an acceptable implementation.

### 1. Mandatory Implementation Order

The implementation MUST follow this order:

1. **Native AI Character Runtime**
   - Create real, persistent AI character entities inside the actual OpenVSRO 1.188 GameServer.
   - AI characters must exist in the server's world as genuine game characters, not simulated UI entries, external bot clients, proxy sessions, or load-test connections.
   - They must participate in the same authoritative world, character, combat, inventory, and progression systems used by normal players.

2. **Combat System**
   - Implement real monster targeting, movement-to-target, attacking, skill selection, buffing, healing, survival, death, and recovery.
   - AI combat decisions and results must be processed by the GameServer's actual gameplay systems.

3. **Navigation and Movement**
   - Implement server-side navigation using the project's actual map, region, collision, movement, and navigation data.
   - AI characters must navigate between hunting areas, monsters, towns, NPCs, party members, and other destinations.
   - Movement must respect the original game's world rules and valid coordinates.

4. **Progression and Character Development**
   - Implement real EXP and SP progression, leveling, skill development, equipment upgrades, inventory management, loot collection, gold management, and farming routines.
   - All changes must go through authoritative server gameplay logic and persist correctly in SQL Server.

5. **Party, Mercenary, Economy, and Advanced AI Systems**
   - Implement these systems on top of the working AI Character Runtime, Combat, Navigation, and Progression foundations.

6. **AI Manager and User Interfaces**
   - Build the standalone management application and native in-game management interfaces only after their underlying gameplay services are functional.
   - Every UI control must invoke a real implemented server-side operation. Do not create buttons for systems that do not exist.

### 2. MOST IMPORTANT FEATURE — SERVER-SIDE OFFLINE AUTOBOT

The core requirement is that a real player's character can continue playing autonomously **after the player closes the Silkroad client and turns off their computer**.

The computer must not remain running, and the client must not remain connected.

Required behavior:

1. A player logs in normally using the original `sro_client`.
2. The player selects and configures the character's AutoBot settings.
3. The player activates Server-Side Offline AutoBot.
4. The GameServer safely transfers control of the character from the human player session to its server-side AI controller.
5. The player can disconnect, close the game, shut down the client, and turn off their computer.
6. The character continues its configured gameplay routines entirely on the server:
   - Hunting and combat.
   - Monster targeting and skill usage.
   - EXP and SP progression.
   - Gold and item collection.
   - Equipment management.
   - Potion and supply management.
   - Inventory handling.
   - Town trips when needed.
   - Repairing equipment and purchasing supplies.
   - Returning to the configured hunting area.
   - Party cooperation when applicable.
   - Recovery after death or other interruptions according to configured rules.
7. When the player returns and logs in again, the same character must be restored with its actual, correct, authoritative state.

**This must be genuine server-side character control, not a background client, virtual client, hidden process, remote desktop, proxy bot, or disconnected client simulation.**

### 3. Character Persistence and Reconnection — ABSOLUTE REQUIREMENT

The implementation must preserve the same character identity and correctly maintain all gameplay state while the player is offline.

At minimum, verify persistence of:

- Character identity and ownership.
- Level, EXP, SP, and skill progression.
- Current HP and MP, with valid recovery rules.
- Gold and currencies.
- Full inventory, item quantities, slots, and equipment.
- Item durability and upgrade attributes.
- Character position, region, and valid world coordinates.
- Current and assigned skills.
- Buff and relevant gameplay states according to their actual expiration rules.
- Party membership, party configuration, and applicable party state.
- Active AutoBot configuration and execution status.
- Relevant quest, job, and progression state.
- Any other character state that the existing game requires to resume correctly.

Use the existing OpenVSRO 1.188 character and world architecture, and inspect the actual SQL Server schema and stored procedures before deciding how persistence should work.

Do not invent parallel character records or create a second incompatible character system.

Implement safe persistence with appropriate transactional boundaries, concurrency protection, and recovery handling. Prevent:

- Lost inventory updates.
- Duplicated items or gold.
- EXP or SP being awarded twice.
- Conflicting human and AI control of the same character.
- Position corruption or invalid region restoration.
- Duplicate AI controllers after reconnect or server restart.
- Party membership inconsistencies.
- Character-state rollback caused by stale client data.

The server must remain the single authority over the character's gameplay state. On reconnection, the client must receive the latest authoritative server state rather than overwriting it with an outdated client snapshot.

### 4. Human Control ↔ Server AI Control

Implement an explicit, safe ownership/control lifecycle:

`Human Online Control → Offline AI Control → Human Reconnection → Human Online Control`

The transition must guarantee that:

- Only one controller can own the character at a time.
- The old player session cannot continue issuing gameplay actions after control transfers.
- The AI controller stops safely when the player resumes control.
- Reconnection does not create two active copies of the character.
- All pending gameplay changes are committed or recovered safely.
- The character resumes from its actual current server-side state.

Also define what happens during server shutdown, crash, restart, database disconnection, and unexpected AI runtime failure. Persist enough state to recover safely without duplicating rewards or losing character progress.

### 5. Implementation Gates — No UI-First Development

Do not consider the AI system implemented merely because the application displays AI characters or configuration screens.

Before moving to the management UI phase, demonstrate the following working gameplay tests:

**Test A — Native AI Character**
- Create a persistent AI character in the actual GameServer.
- Spawn it into a valid game region.
- Verify that it behaves as a real server-side character.

**Test B — Autonomous Gameplay**
- Let it locate monsters, move, attack, kill monsters, collect drops, and gain real EXP, SP, and gold.
- Verify all results through actual server state and SQL persistence.

**Test C — Offline Player AutoBot**
- Configure a real player character.
- Enable server-side AutoBot.
- Disconnect the client and shut down the computer.
- Verify that the character continues operating on the server.

**Test D — Reconnection and State Integrity**
- Reconnect using the original client.
- Verify that the same character has the correct inventory, gold, EXP, SP, level, position, equipment, and applicable party state.
- Verify that no items, currency, rewards, or progression were duplicated or lost.

**Test E — Restart and Recovery**
- Test GameServer restart and unexpected interruption.
- Verify that AI execution and character state recover according to the documented recovery policy.

### 6. Definition of Done

The Native AI Character Runtime and Offline AutoBot foundation are NOT complete until these tests pass against the actual OpenVSRO 1.188 server and SQL Server database.

Do not replace missing functionality with mock data, fake characters, client-side automation, proxy bots, load-test clients, or UI-only demonstrations.

**Final priority: Build the real server-native AI character first. Make it play the actual game. Make a real player's character continue playing after their computer is turned off. Prove that the same character returns with its complete, correct state. Only then build the management experience around it.**

## EXPANDED AI PLAYERS, LIVING WORLD & NEW GAMEPLAY SYSTEMS

Extend the existing OpenVSRO vSRO 1.188 AI Players implementation plan with the following gameplay systems:

1. Living AI World Population
2. AI Personality, Memory and Relationships
3. Dynamic AI Goals and Decision Engine
4. Dynamic World Events
5. AI Rival Parties
6. AI Guilds and Territory Control
7. Bounty Hunter System
8. AI Mercenary Marketplace
9. Dynamic Economy and Market Intelligence
10. Dynamic Quest Generator
11. Unique Hunting and Advanced Boss Mechanics
12. AI Companion and Personal Taxi
13. Dynamic Trade and Caravan Gameplay
14. AI Alchemy and Crafting
15. Seasonal Progression and Battle Pass
16. Dynamic Achievements and Titles
17. Reputation and Faction System
18. AI Social and Relationship System
19. Dynamic Monster Ecosystem
20. Procedural Dungeons and Instances
21. Player-Driven Contracts and Missions
22. Offline Activity Scheduler
23. World History and News
24. AI World Director
25. AI Challenge and Competitive Modes

### Mandatory integration requirements

- Audit the actual OpenVSRO source, original sro_client, Media.pk2 and SQL Server databases before implementation.
- Identify which systems already exist, which can be extended, and which require new native gameplay services.
- Implement each system as real server-authoritative gameplay, not a standalone UI demonstration.
- Use the actual vSRO 1.188 gameplay architecture and existing character, item, combat, party, guild, quest, job and world systems where available.
- Keep the Native AI Character Runtime, Combat, Navigation, Progression and Offline AutoBot foundation as the first implementation priority.
- AI characters must use valid gameplay actions and resource rules. No free items, gold, EXP or fabricated market activity.
- Every new feature must have configurable enable/disable controls, permissions, persistence, logging, recovery and test coverage.
- Implement all necessary SQL migrations safely and document their dependencies.
- Integrate management into the standalone Control Management Panel after the corresponding backend system is functional.
- Implement original native client UI only where needed, without DevKit, injection, overlays or external bot clients.
- Respect original client protocol and asset limitations; explicitly document any feature requiring native client changes.
- Provide a Feature Catalog, Dependency Matrix, Database Matrix, Client Capability Matrix and implementation roadmap before coding the expanded systems.
- Test economy balance, duplicate rewards, concurrent actions, restart recovery and human/AI control ownership.
- Do not claim a feature is complete unless its actual gameplay, persistence and integration tests pass.

### Final objective

Build a living Silkroad world where AI characters, human players, quests, events, parties, guilds, trade, economy and progression interact through real native gameplay systems.

All advanced systems must build upon the same authoritative GameServer runtime and remain individually configurable from the standalone CMP.

# EXPANDED GAMEPLAY SYSTEMS — LIVING WORLD ROADMAP

Extend the existing OpenVSRO vSRO 1.188 project with the following additional gameplay systems.

These are proposed modules for implementation after the core Native AI Character Runtime and Offline AutoBot foundation is functional.

## Additional Systems

26. Dynamic World Territory System
27. Dynamic World Difficulty
28. Living NPC and Town Simulation
29. World Resource and Gathering System
30. Character Specialization and Mastery
31. Dynamic Dungeon Affixes
32. Dynamic Loot and Reward Director
33. World Discovery and Exploration
34. Dynamic Rivalry and Nemesis System
35. Cooperative World Objectives
36. Player Housing and Personal Bases
37. Guild Development and Guild Research
38. Dynamic World Boss Campaigns
39. Adaptive AI Dungeon Master
40. Ranked PvP and Seasonal Competition
41. AI Team Tactics and Coordination
42. AI Behavioral Adaptation
43. AI Recruitment and Companion Training
44. Multi-Character Account Automation
45. Dynamic World Campaign and Factions
46. Treasure Hunts and Expeditions
47. AI Population Lifecycle
48. Dynamic Tutorial and New Player Assistance
49. World Economy and Production Contracts
50. World Simulation and Scenario Builder

## Architecture Requirements

Do not implement these as 25 unrelated systems.

Build reusable native gameplay services that can support multiple modules:

- World State Service
- AI Character Runtime
- AI Decision and Goal Service
- Gameplay Event Bus
- Objective and Mission Engine
- Rules and Conditions Engine
- Reward Distribution Service
- Economy and Resource Service
- Territory and Faction Service
- Scheduling Service
- Persistent Activity Service
- Character Control Ownership Service
- Instance and Encounter Service
- Progression Service
- Administrative Configuration Service
- Audit and Recovery Service

These are proposed logical responsibilities, not mandatory new projects or classes. First inspect the existing source and reuse its actual architecture wherever appropriate.

## Data-Driven Gameplay

The Admin must be able to configure supported gameplay without recompiling the GameServer.

Support configurable:

- Feature enable/disable.
- Gameplay templates.
- Level requirements.
- Eligibility conditions.
- Spawn groups.
- Reward tables.
- Event schedules.
- AI participation.
- Population limits.
- Cooldowns.
- Activity duration.
- Economy budgets.
- Success and failure conditions.
- Regional restrictions.
- Party and Guild requirements.

Configuration must be validated before activation.

## AI and Human Gameplay Integration

AI characters and human players should interact through the same authoritative gameplay rules wherever applicable.

AI characters must:

- Use actual character state.
- Use valid movement and combat actions.
- Earn rewards through real gameplay.
- Consume actual resources.
- Respect inventory capacity.
- Respect skill requirements.
- Respect party and guild rules.
- Respect item ownership.
- Respect event eligibility.
- Persist their state correctly.
- Recover safely after server restart.

Do not fabricate gold, items, progression, market activity, or gameplay results.

## Implementation Priority

Phase 1:
Native AI Character Runtime and character ownership.

Phase 2:
Combat, navigation, progression, inventory, loot and persistence.

Phase 3:
Real player Offline AutoBot, disconnect, reconnection and recovery.

Phase 4:
AI Party, companions, mercenaries and coordination.

Phase 5:
Economy, gathering, trading, crafting and resource simulation.

Phase 6:
Dynamic world events, quests, world bosses and cooperative objectives.

Phase 7:
Guilds, territories, factions, campaigns and competitive gameplay.

Phase 8:
Advanced world simulation, exploration, housing and scenario building.

Phase 9:
Complete management integration and native client interfaces for implemented systems.

Do not treat the roadmap as permission to implement every module simultaneously.

## Management Requirements

Every completed system must be manageable from the standalone Control Management Panel.

The CMP must support relevant:

- Enable/disable controls.
- Configuration editing.
- Live status.
- Activity monitoring.
- Administrative actions.
- Validation.
- Audit history.
- Safe shutdown and recovery.

The CMP is a management client, not the gameplay runtime.

The GameServer must continue running gameplay and AI activities independently when the CMP is closed.

## Client Compatibility

Target vSRO 1.188.

Use the original sro_client architecture and native Silkroad UI.

Audit existing client capabilities before introducing new packets, interfaces, assets, or world interactions.

Do not use DevKit, injected DLLs, external bot clients, proxies, memory patches, or overlay-based gameplay.

Explicitly document which features require:

- GameServer changes.
- Database changes.
- Stored procedures.
- Client source changes.
- Protocol extensions.
- Media.pk2 changes.
- Native client UI.
- CMP changes.

## Mandatory Quality Gates

For every module:

1. Audit existing source and database functionality.
2. Identify dependencies and reusable services.
3. Define the gameplay rules.
4. Define persistence and ownership.
5. Implement the authoritative backend.
6. Implement recovery and concurrency protection.
7. Test actual gameplay.
8. Integrate the CMP.
9. Add native client UI where required.
10. Document operational configuration.

Do not mark a module complete based on UI, database tables, or placeholder code alone.

## Final Objective

Create a fully integrated, persistent, configurable living Silkroad world where human players, autonomous AI characters, offline player characters, parties, guilds, merchants, quests, events, territories, and the economy interact through real native gameplay systems.

All systems must build on the same authoritative GameServer runtime and remain individually configurable.

Preserve the original vSRO 1.188 gameplay behavior when optional systems are disabled.


# Concrete Feature Catalog — Domain by Domain

Target: OpenVSRO / vSRO 1.188. This standalone catalog is implementation scope, not proof that features already exist in the source or any paid filter. Audit each feature against the actual source and database. Native server logic is authoritative; original sro_client provides applicable UI; standalone CMP manages configuration and operations. No DevKit, injected DLL, external bot client or overlay dependency.

## 1. Core Server Management
- Global server settings management.
- Enable/Disable لكل Gameplay System.
- Live configuration reload بدون Restart للـ Systems التي تدعم ذلك.
- Scheduled configuration changes.
- Per-region configuration.
- Per-event configuration.
- Per-character configuration overrides.
- Server maintenance mode.
- Maintenance countdown and announcements.
- Server-wide message scheduler.
- Global rate profiles: EXP, SP, Gold, Drop, Skill.
- Weekend and holiday rate presets.
- Rate multiplier stacking rules.
- Configuration history and rollback.
- System dependency validation.
- Runtime system status dashboard.
- Background job monitoring.
- Failed operation retry management.
- Server startup configuration profiles.

## 2. Native Player Menu & Client UI
- Main Premium Systems Menu.
- Configurable side icons.
- Dynamic menu categories.
- Native Silkroad windows using original client UI.
- Menu visibility by level.
- Menu visibility by event state.
- Menu visibility by character eligibility.
- Notification badges.
- New reward indicator.
- Event countdown window.
- Server information window.
- Character statistics window.
- Unique tracking window.
- Achievement window.
- Battle Pass window.
- AutoBot control window.
- AI Companion window.
- Party Finder window.
- Dungeon Finder window.
- Marketplace window.
- Guild management window.
- Configurable button actions.
- Client-side localization through Media.pk2.
- Persistent player UI preferences.
- Native window open/close state management.

## 3. Character Management
- Character information viewer.
- Character rename service.
- Character appearance service.
- Character title selection.
- Character name color selection.
- Guild name color selection.
- Character profile and biography.
- Character online time tracking.
- Character playtime rewards.
- Character level history.
- Character build presets.
- Equipment loadout presets.
- Skill loadout presets where supported.
- Character transfer service with validation.
- Character recovery workflow.
- Character unstuck service.
- Town return service with cooldown.
- Character rename history.
- Character deletion confirmation workflow.
- Character-specific service cooldowns.
- Character profile inspection.

## 4. Account & Player Services
- Account-wide reward progression.
- Account-wide achievement progression.
- Account-wide daily reward limits.
- Account-wide event participation limits.
- Account-wide seasonal progression.
- Account-wide cosmetic unlocks.
- Account-wide service cooldowns.
- Account reward mailbox.
- Account character overview.
- Account service purchase history.
- Account-bound reward claiming.
- Premium membership tiers.
- Premium membership expiration.
- Premium benefit configuration.
- Membership renewal.
- Account-wide reward eligibility.
- Account-level progression dashboard.

## 5. Economy & Currency
- Gold tracking.
- Silk balance integration.
- Event currency.
- PvP currency.
- Dungeon currency.
- Achievement currency.
- Season currency.
- Guild currency.
- Custom currency definitions.
- Currency exchange NPC.
- Configurable exchange rates.
- Currency earning rules.
- Currency spending rules.
- Currency daily limits.
- Currency transaction history.
- NPC shop price management.
- Dynamic shop pricing.
- Gold sinks.
- Item repair fee configuration.
- Teleport fee configuration.
- Auction listing fees.
- Marketplace transaction fees.
- Economy statistics.
- Currency circulation dashboard.
- Reward payout tracking.

## 6. Item & Inventory Management
- Custom item definitions.
- Item reward bundles.
- Item preview.
- Item comparison.
- Item linking in chat.
- Item collection system.
- Item rarity tiers.
- Item collection rewards.
- Item binding rules.
- Character-bound items.
- Account-bound items.
- Guild-bound items.
- Item expiration.
- Rental equipment.
- Rental expiration notifications.
- Item exchange recipes.
- Item upgrade recipes.
- Item dismantling.
- Item recycling.
- Item salvage materials.
- Item cooldown groups.
- Item usage limits.
- Inventory expansion services.
- Storage expansion services.
- Item delivery mailbox.
- Pending reward delivery.
- Item ownership history.
- Item drop history.
- Item pickup rules.
- Party loot distribution.
- Item reward claim tracking.

## 7. Alchemy & Enhancement
- Configurable enhancement rates.
- Enhancement level-specific rates.
- Item category-specific rates.
- Lucky Powder effects.
- Enhancement protection items.
- Enhancement failure penalties.
- Enhancement pity progression.
- Enhancement event profiles.
- Enhancement material requirements.
- Stone application rules.
- Magic option reroll.
- Attribute reroll.
- Socket management where supported.
- Enhancement history.
- Global enhancement announcements.
- High-level enhancement ranking.
- Alchemy statistics.
- Alchemy event leaderboards.
- Alchemy tournament.
- Alchemy reward milestones.
- Alchemy feature enable/disable by item type.

## 8. PvP & Combat Rules
- Global PvP enable/disable.
- Region-specific PvP rules.
- Job suit PvP rules.
- Cape PvP rules.
- Guild war rules.
- Duel system.
- Ranked duels.
- Unranked duels.
- PvP matchmaking.
- 1v1, 2v2, 3v3 and 5v5 matches.
- Matchmaking rating.
- Seasonal PvP rankings.
- PvP kill streaks.
- Multi-kill announcements.
- First blood rewards.
- Revenge kill tracking.
- PvP assist tracking.
- Damage contribution statistics.
- PvP death penalties.
- PvP respawn timers.
- Spawn protection.
- PvP level brackets.
- Equipment eligibility rules.
- Skill restrictions by arena.
- Potion restrictions by arena.
- Berserk restrictions by arena.
- Team balancing.
- PvP match history.
- Spectator mode.
- PvP tournament brackets.

## 9. Job & Trading Systems
- Trader, Hunter and Thief progression.
- Job level progression.
- Job-specific EXP rates.
- Job-specific reward currencies.
- Job reputation.
- Job rank titles.
- Job suit requirements.
- Job equipment restrictions.
- Job activity schedules.
- Job region restrictions.
- Job party rules.
- Job transport capacity.
- Job transport HP configuration.
- Trade route definitions.
- Trade route distance rewards.
- Dynamic trade route demand.
- Trade goods price profiles.
- Trade caravan events.
- Trader escort missions.
- Thief ambush missions.
- Hunter bounty missions.
- Job contracts.
- Daily job missions.
- Weekly job missions.
- Job kill rankings.
- Job delivery rankings.
- Job activity history.
- Job season rewards.

## 10. Unique & Boss Management
- Unique spawn schedule.
- Random spawn locations.
- Fixed spawn locations.
- Multiple spawn points.
- Spawn interval configuration.
- Spawn countdown.
- Spawn announcements.
- Death announcements.
- Unique kill history.
- Unique killer rankings.
- Unique damage rankings.
- Party damage contribution.
- Guild damage contribution.
- Top damage rewards.
- Last hit rewards.
- Participation rewards.
- Unique reward pools.
- Unique drop profiles.
- Unique respawn rules.
- Unique despawn timers.
- Unique event instances.
- Unique encounter phases.
- Boss enrage mechanics.
- Boss minion summons.
- Boss region boundaries.
- Boss difficulty profiles.
- Unique encyclopedia.
- Upcoming unique calendar.
- Per-unique enable/disable.
## 11. Event Engine
### Event types
- Survival Arena.
- Last Man Standing.
- Team Deathmatch.
- Capture the Flag.
- Battle Royale.
- Free For All and King of the Hill.
- Hide and Seek.
- Search and Destroy.
- Monster Invasion.
- Unique Hunt.
- Boss Rush.
- Defend the NPC.
- Protect the Caravan and Escort Mission.
- Treasure Hunt.
- GM Hunt.
- Guild Tournament.
- Job Tournament.
- Race Event.
- Quiz.
- Trivia and Alchemy Event.
- Dungeon Challenge.
- Survival Waves.
- Territory Capture and Seasonal Festival.
### Event controls
- Registration NPC.
- Fees.
- Level and participant limits.
- Individual.
- Party and guild registration.
- Automatic team assignment and balancing.
- Uniforms.
- Event-only equipment and skills.
- Region allocation.
- Simultaneous instances.
- Countdown.
- Rounds.
- Elimination.
- Respawn and spectator access.
- Participation/winner rewards.
- Leaderboards.
- Cancellation and safe return.
- History.
- Scheduling.
- Manual start/stop from CMP.

## 12. Guild & Union Systems
- Guild profiles.
- EXP.
- Levels.
- Reputation.
- Achievements.
- Daily/weekly missions.
- Contributions and leaderboards.
- Treasury.
- Donations.
- Reward distribution.
- Shop.
- Currency.
- Skills and buffs.
- Recruitment board.
- Applications and activity tracking.
- War declarations.
- Scoring.
- Limits and history.
- PvP and seasonal rankings.
- Union management and event registration.
- Alliance objectives.
- Storage permissions and member roles.

## 13. Fortress War & Territory
- Fortress schedule.
- Registration.
- Attacker/defender registration.
- Owner history.
- Taxes and treasury.
- NPCs.
- Gates.
- Walls.
- Defense and guard upgrades.
- Siege objectives and capture points.
- Reward distribution.
- Owner benefits.
- Guild rankings.
- War statistics.
- Damage and participation rewards.
- Territory ownership.
- Capture timers.
- Control points.
- Resource generation.
- Periodic rewards.
- Seasonal resets and war history.

## 14. Quest & Mission Engine
- Daily.
- Weekly.
- Monthly.
- Seasonal.
- Story.
- Repeatable.
- Account.
- Character.
- Guild.
- Party and job quests.
- Kill monster/unique.
- Collect/deliver item.
- Visit region.
- Talk to NPC.
- Complete dungeon.
- Win PvP.
- Trade and craft objectives.
- Multi-stage and branching chains.
- Prerequisites.
- Level and time limits.
- Failure conditions and cooldowns.
- Reward selection.
- Progress tracker.
- Journal.
- Reward history.

## 15. Achievement & Title Systems
- Kill.
- Unique.
- PvP.
- Job.
- Guild.
- Dungeon.
- Crafting.
- Alchemy.
- Exploration.
- Collection.
- Playtime.
- Seasonal.
- Hidden and account achievements.
- Multi-tier progress.
- Progress bars.
- Points.
- Reward claims and leaderboards.
- Title unlock conditions.
- Collection.
- Selection.
- Colors.
- Rarity.
- Temporary/permanent titles.
- Expiration and display preferences.
- Achievement notifications.

## 16. Battle Pass & Season Engine
- Free and premium tracks.
- Season dates.
- Levels and EXP.
- Daily.
- Weekly and seasonal missions.
- Mission reroll and catch-up.
- Reward preview.
- Individual/claim-all rewards.
- Premium activation.
- Season currency.
- Shop.
- Leaderboard.
- Exclusive titles/cosmetics and completion rewards.
- Season archive and rollover.
- Account/character progression.
- Delivery history.

## 17. Attendance & Reward Systems
- Daily login.
- Monthly calendar.
- Consecutive login.
- Weekly.
- Weekend and holiday rewards.
- New/returning player.
- Playtime.
- Level and online milestone rewards.
- Account-wide attendance.
- Missed-day recovery.
- Streak bonuses.
- Configurable calendar.
- Claim window.
- Expiration and preview.
- Automatic/manual delivery.
- Pending mailbox.
- Claim history and duplicate prevention.

## 18. Ranking & Leaderboards
- Character level.
- EXP.
- SP.
- Gold.
- PvP kills/win rate.
- Job.
- Unique kills/damage.
- Guild.
- Union.
- Fortress.
- Dungeon speed.
- Event.
- Achievement.
- Alchemy.
- Collection and season rankings.
- Weekly.
- Monthly.
- All-time.
- Class and level brackets.
- Snapshots and scheduled rewards.
- In-game ranking browser and profile inspection.

## 19. Dungeon & Instance Engine
- Dungeon definitions.
- Entry NPC.
- Level/party requirements.
- Tickets.
- Daily/weekly limits and cooldowns.
- Normal.
- Hard.
- Elite and nightmare difficulties.
- Private party.
- Guild and solo instances.
- Allocation and lifetime.
- Stages.
- Monster waves.
- Bosses.
- Objectives.
- Checkpoints.
- Party wipes.
- Re-entry and time limits.
- Completion and bonus rewards.
- Speed ranking.
- History.
- Safe exit and cleanup.

## 20. NPC & World Management
- NPC definitions.
- Spawn positions/schedules.
- Dialogs.
- Service categories.
- Shops/prices.
- Teleports.
- Quests and event registration.
- Reward exchange.
- Visibility conditions.
- Region restrictions.
- Temporary.
- Seasonal and event NPCs.
- World announcements.
- Object spawning/despawning.
- Region activity.
- Dynamic events.
- Progress.
- Reward thresholds and history.

## 21. Marketplace & Stall Network
- Global stall browser.
- Search by item name.
- Degree.
- Enhancement.
- Attributes.
- Price and seller.
- Comparison and location.
- Stall teleport.
- Favorites.
- Price watchlist.
- Price history and average price.
- Listings.
- Purchases.
- Expiry.
- Cancellation.
- Bidding.
- Buyout and settlement.
- Seller/buyer history.
- Offline stall persistence.
- Expiration.
- Sale notifications and earnings collection.

## 22. Teleport & Travel
- Global menu.
- Favorites and recent destinations.
- Level.
- Quest.
- Guild and event restrictions.
- Cost.
- Cooldown and combat restrictions.
- Party/guild teleport.
- Town return and unstuck.
- Dungeon entrance teleport.
- Unique location guidance.
- Job route guidance.
- Region map integration and service history.

## 23. Party & Social Systems
- Party finder.
- Advertisements.
- Activity categories.
- Level/class requirements.
- Applications.
- Approval and expiration.
- Leader transfer.
- Ready checks.
- Roles.
- Loot settings.
- Objectives.
- Shared missions.
- Dungeon and event registration.
- Friend notes and activity notifications.
- Mentor/apprentice progression and rewards.
- Reputation.
- Profiles.
- Inspection and commendations.

## 24. Cosmetics & Customization
- Character/guild name colors.
- Title colors and collection.
- Costume collection.
- Rental and preview.
- Unlocks.
- Reward shop.
- Expiry and presets.
- Emote collection/unlocks.
- Profile.
- Guild and seasonal badges.
- Kill/teleport effects.
- Auras.
- Account/character ownership and visibility preferences.

## 25. Mail & Reward Delivery
- Player.
- System.
- Event.
- Auction and offline reward mailboxes.
- Item.
- Currency and bundle attachments.
- Individual and claim-all attachments.
- Read status.
- Expiration and notifications.
- Delivery retry.
- Pending queue.
- History.
- Failed delivery recovery.
- Inventory capacity validation and account/character mailboxes.

## 26. Notification & Announcement Engine
- Global.
- Region.
- Guild.
- Party and character notices.
- Event.
- Unique spawn/death.
- PvP streak.
- Enhancement.
- Achievement and level notices.
- Reward availability.
- Marketplace sale and dungeon completion notices.
- Scheduled/rotating announcements.
- Priority.
- Templates.
- Duration.
- Channels.
- Player preferences and history.

## 27. Native AI Character Runtime
### Runtime
- AI lifecycle.
- Spawn/despawn.
- Identity.
- Persistence.
- Ownership.
- State machine.
- Decision loop and action queue.
- Behavior profiles.
- Activity scheduling.
- Runtime limits.
- Cleanup and statistics.
### Combat
- Target selection/priority.
- Skill rotations.
- Cooldown awareness.
- Resource management.
- HP/MP recovery and buffs.
- Party support.
- Aggro.
- Target switching.
- Disengagement.
- Death/recovery and difficulty profiles.
- Melee.
- Ranged.
- Support and healer behaviors.
### Navigation
- Destination selection.
- Waypoints.
- Patrols.
- Region transitions.
- NPC navigation.
- Pursuit.
- Obstacle-aware movement.
- Route recalculation.
- Stuck recovery.
- Town return.
- Dungeon/trade navigation and safe destination validation.
### Progression
- Level.
- EXP.
- SP.
- Equipment and skill progression.
- Inventory management.
- Loot evaluation and equipment comparison.
- Potion restocking.
- Repair.
- Quests.
- Activity selection.
- Rewards.
- Goals and persistent progression state.

## 28. Offline AutoBot — Actual Player Character
- Start.
- Stop.
- Pause and resume.
- Offline farming and online assisted farming.
- Client-independent server runtime.
- Server-side session ownership.
- Disconnect/reconnect handover.
- Prevention of simultaneous control and persistent configuration.
- Farming regions/waypoints.
- Target selection.
- Skill presets.
- HP/MP thresholds and buff refresh.
- Loot preferences.
- Pickup categories.
- Inventory-full behavior.
- Durability.
- Town return and potion purchasing.
- Session duration and daily limits.
- Rewards.
- History and EXP/SP/gold/item statistics.
- Death/stuck recovery.
- Server restart recovery.
- Activity dashboard.
- Eligibility.
- Region availability and restricted events.
- Manual control restoration on reconnect. Farming must continue on the server with the player's client and PC closed.
- Prevent duplicate sessions and rewards.

## 29. AI Companion & Mercenary
- Recruit/dismiss.
- Ownership.
- Persistence.
- Class.
- Role.
- Equipment.
- Skill profile.
- Progression and loyalty.
- Hiring cost and contract duration.
- Follow.
- Assist.
- Defend.
- Heal.
- Revive and formation behavior.
- Party membership.
- Dungeon eligibility.
- Death/recovery.
- Inventory rules.
- Activity history and management menu.

## 30. Living World & Dynamic Activities
- Dynamic monster population.
- Regional activity.
- Patrols.
- Groups.
- Reinforcements and territorial behavior.
- Invasions.
- Danger levels.
- World event triggers.
- Stages.
- Contribution.
- Rewards.
- Failure conditions and cooldowns.
- NPC schedules.
- Dynamic/traveling merchants.
- Treasure locations.
- Resource nodes and respawn.
- Seasonal changes.
- Server-wide objectives.
- Community goals.
- World boss progression and calendar.

## 31. Crafting & Gathering
- Professions.
- Levels and EXP.
- Gathering nodes.
- Respawn schedules and rarity.
- Recipes.
- Unlock requirements.
- Materials.
- Stations.
- Duration.
- Success/failure.
- Critical success and quality tiers.
- Crafting queue.
- Completion rewards.
- Refinement.
- Material combination.
- Dismantling and recycling.
- Commissions.
- Achievements and leaderboard.

## 32. Collection & Exploration
- Monster.
- Unique and item encyclopedias.
- Equipment.
- Costume and title collections.
- Region/map/NPC/hidden location discovery.
- Exploration milestones.
- Set completion and reward claims.
- Account/character collections.
- Points.
- Ranking.
- Progress notifications and history.

## 33. Scheduler & Automation
- One-time.
- Daily.
- Weekly.
- Monthly.
- Seasonal and recurring interval jobs.
- Event start/registration/end.
- Unique spawn.
- Reward payout.
- Ranking reset.
- Season rollover and rate profile schedules.
- Announcements.
- NPC spawn/despawn and configuration activation schedules.
- Execution history.
- Retries.
- Pause/resume.
- Manual execution.
- Missed schedule recovery.
- Timezone and concurrency limits.

## 34. CMP — Control Management Panel
### Dashboard
- Server status.
- Online players.
- AI characters.
- AutoBot sessions.
- Active/upcoming events and instances.
- Unique status and rate profiles.
- Economy summary.
- Reward delivery status.
- Scheduled jobs and recent administrative actions.
### Management screens
- Global Settings.
- Character.
- Account Services.
- Item.
- Shop.
- Currency.
- Reward.
- Alchemy.
- PvP.
- Job.
- Unique and Event managers.
- Guild.
- Fortress.
- Quest.
- Achievement.
- Season.
- Attendance Calendar.
- Dungeon.
- NPC.
- Marketplace and Teleport managers.
- AI Character.
- AutoBot.
- Companion.
- World Event.
- Crafting.
- Collection.
- Notification and Scheduler managers.
### Applicable controls per system
- Enable/disable.
- Create.
- Edit.
- Duplicate.
- Valid deletion.
- Search/filter.
- Import/export and validation.
- Preview.
- Draft.
- Publish.
- Live apply where supported.
- Scheduled activation.
- Active configuration.
- History and rollback.
- Runtime status.
- Statistics and execution history. Every control must invoke a real supported server operation.
- No fake success.

## 35. SQL Server & Persistence
- Audit actual vSRO 1.188 schemas and reuse verified existing objects before designing additive migrations.
- Persist feature configurations.
- Activation states.
- Versions.
- Character/account services.
- Deliveries.
- Claims and currency transactions.
- Persist event definitions/schedules/registrations/results/rewards.
- Unique spawns/kills.
- PvP matches/ranking snapshots.
- Persist guild progression/contributions.
- Territory ownership.
- Quests/progress.
- Achievements/progress.
- Seasons/progression and attendance.
- Persist dungeon definitions/completions.
- Marketplace listings/transactions.
- Offline stalls.
- AI state/profiles.
- AutoBot configurations/sessions and companion ownership/progression.
- Persist scheduler jobs/executions.
- Pending rewards and configuration change history.
- For each feature determine actual tables.
- Keys.
- Constraints.
- Indexes.
- Views.
- Stored procedures.
- Transactions.
- Triggers only when justified.
- Migrations.
- Rollback.
- Seeds and retention.
- Do not create redundant tables or triggers merely because a feature is listed. Verify actual native objects and source usage.

## Implementation contract
- Assign each feature a stable ID.
- Source classification.
- Evidence.
- Status.
- Dependencies.
- Priority.
- Acceptance criteria and test plan.
- Record server source.
- SQL objects.
- Client source.
- PK2 assets.
- Packets.
- CMP controls and applicable persistence. Explain non-applicable layers.
- Audit the actual vSRO 1.188 schema.
- Reuse verified native objects. Do not assume vSRO 1.274 compatibility or create redundant tables/triggers.
- Start with Native AI Character Runtime.
- Then Combat.
- Navigation and Progression.
- Then Offline AutoBot.
- Companions/party and world integration.
- Offline AutoBot operates on the actual player character on the server while the client and computer are closed. Reconnect must restore manual control without duplicate sessions.
- Inventory or rewards.
- CMP is standalone and optional for runtime operation. Original sro_client and PK2 resources provide native UI.
- No DevKit.
- Injection.
- Hooks or overlays.
- Classify native existing.
- Commercial parity (with evidence).
- New custom features. Identify verified blockers. Do not mark complete without applicable end-to-end tests.

---

# PART 2 — ADDITIVE REQUIREMENTS: CPM, GM UI, ADDITIONAL FEATURES, DATABASE & PK2 FORENSIC AUDITS

The following additive specification is retained in full. It supplements Part 1 and is authoritative for clarifications identified within it.

---

# OPENVSRO — MERGED REQUIREMENTS ADDENDUM
## Native AI Ecosystem + Gameplay Features + Standalone CPM + In-Game GM Panel

**Target:** OpenVSRO / Silkroad Online **vSRO 1.188 only**.

This document is an additive, mandatory extension to the full **FULL NATIVE AI PLAYERS & AUTONOMOUS GAMEPLAY SYSTEM** specification and its **Concrete Feature Catalog — Domain by Domain**. Keep every original AI requirement, implementation phase, security rule, performance requirement, test, and deliverable. Do not replace or reduce the original scope. Where this addendum clarifies an older or ambiguous instruction, this addendum is authoritative.

---

# A. AUTHORITATIVE PROJECT DECISIONS

## A.1 Three distinct components — do not confuse them

The project has three separate execution surfaces:

1. **`OpenVSRO.ControlPanel.exe` — standalone CPM desktop application.** This is the central administration and configuration application. It manages the AI ecosystem and all configurable gameplay features. It is not an in-game window, not SMC, and not a browser-only page.
2. **Native in-game UI inside the original `sro_client`.** This includes player-facing feature windows and a dedicated **GM UI Panel** for authorized live GM actions. It is built with the original Silkroad client UI framework and original client source.
3. **OpenVSRO GameServer and related server services.** These own all authoritative gameplay, AI behavior, validation, transactions, configuration activation, persistence, and runtime state. They continue operating when both the CPM and all clients are closed.

The CPM is a management client, not the gameplay runtime. Closing `OpenVSRO.ControlPanel.exe` must not stop AI characters, Offline AutoBot, scheduled gameplay, events, or any other server feature.

## A.2 SMC is out of scope

- Do not add new feature management to SMC.
- Do not require SMC to configure, enable, disable, monitor, or operate any feature in this specification.
- Do not create SMC screens, SMC plugins, SMC stored-procedure workflows, or SMC runtime dependencies for these systems.
- Do not make the new CPM depend on SMC internals.
- Existing SMC functionality may remain untouched for legacy server administration, but it is not the management surface for this project scope.

All new administration, feature configuration, AI management, and operational monitoring belong in `OpenVSRO.ControlPanel.exe`.

## A.3 CPM technology and executable requirements

- Deliver a real standalone Windows desktop application named **`OpenVSRO.ControlPanel.exe`**.
- Inspect the repository for an existing CPM project and preserve its established technology, coding conventions, and architecture where suitable.
- If no usable CPM application exists, select and document a maintainable Windows desktop application stack compatible with the repository and target operating environment. Do not silently substitute a web page or SMC screen.
- Build a distributable Release executable and document its runtime dependencies, configuration, installation, upgrade, and connection setup.
- CPM communicates with authenticated GameServer management services. It must not implement gameplay rules independently or use direct SQL writes as a substitute for runtime operations.
- SQL Server remains the persistence layer where appropriate; GameServer remains authoritative for online world state.
- CPM must be able to reconnect after a network interruption and refresh actual server state rather than displaying stale optimistic success.
- Provide role-based authorization, secure authentication, audit history, request IDs/idempotency, operation timeouts, and explicit success/failure results.

## A.4 In-game GM UI versus CPM responsibilities

**CPM responsibilities:** feature configuration, feature enable/disable, AI population configuration, AutoBot administration, schedules, limits, templates, permissions, economy controls, monitoring, statistics, logs, and administrative lifecycle operations.

**In-game GM UI responsibilities:** immediate, authorized GM actions while playing, such as item delivery, player inspection, teleport, heal/revive, notices, spawn/despawn where supported, event controls where authorized, and other live actions. It also provides a convenient view of relevant runtime status.

Where both interfaces expose the same operation, they must call the same validated server-side service. Do not duplicate gameplay/business logic in CPM and `sro_client`.

## A.5 Preserve the AI implementation priority

The existing mandatory priority is unchanged:

1. Native AI Character Runtime and character ownership lifecycle.
2. Real combat integration.
3. Native navigation and movement.
4. Real progression, inventory, loot, and persistence.
5. Offline AutoBot for a real player character, including disconnect/reconnect/restart recovery.
6. AI party, mercenary, taxi, economy, job, social, quest, and world systems.
7. CPM and native client interfaces only after their backend operations exist and pass the required tests.

The additions below must be catalogued immediately, but must not cause UI-first implementation or displace the core AI foundation.

---

# B. ADD TO THE CONCRETE FEATURE CATALOG

Append the following domains after the existing Domain 35. Assign stable IDs exactly as shown. Each subfeature must receive its own audit/status record in the implementation catalog; do not collapse multiple requirements into a single vague checkbox.

# 36. Magic Pop Auto Play & Animation Controls

## 36.1 Player-facing functionality

- Native Magic Pop Auto Play entry point in the original `sro_client` UI.
- Start automatic attempts.
- Pause automatic attempts.
- Resume automatic attempts.
- Stop automatic attempts.
- Configure attempt count where allowed by server policy.
- Display remaining attempts.
- Display required and consumed materials.
- Display obtained reward after each completed server result.
- Display current Auto Play state.
- Display server rejection or validation reason.
- Stop automatically when the configured attempt count is reached.
- Stop automatically when required materials are exhausted.
- Stop automatically when inventory capacity or reward-delivery constraints prevent continuation.
- Stop safely on disconnect, character control transfer, server shutdown, or invalid session state.
- Prevent the player from submitting overlapping or duplicate attempts.

## 36.2 Animation controls

- Reduce Magic Pop result-animation duration.
- Fast animation mode.
- Optional skip/short-result-animation mode, if compatible with the original client presentation and server result sequence.
- Configurable minimum display duration so the result remains understandable.
- Configurable animation mode per server policy.
- Do not let animation completion determine reward generation or grant timing.
- The server result must remain authoritative even if the client animation is skipped, interrupted, or not displayed.

## 36.3 Server and economy rules

- Inspect and reuse the actual vSRO 1.188 Magic Pop implementation, item/material definitions, reward tables, random selection, and persistence.
- Preserve the actual configured probability and reward rules. Do not improve odds, reroll silently, or create an alternate reward engine unless explicitly approved as a separate feature.
- Validate character eligibility, item/material ownership, quantity, inventory capacity, attempt limits, and cooldowns server-side for every attempt.
- Deduct materials and grant rewards through the actual authoritative item and inventory allocation paths.
- Make each attempt atomic and idempotent; duplicate requests must never duplicate rewards or consume materials twice.
- Persist attempt history and failure reasons as required by the existing database architecture.
- Handle disconnects and server restarts without losing or duplicating a committed result.
- Keep animation speed strictly cosmetic; it must not bypass server cooldowns, attempt processing, reward validation, or rate limits.

## 36.4 CPM management

- Enable/disable Magic Pop.
- Enable/disable Auto Play.
- Configure maximum attempts per request and applicable account/character limits.
- Configure attempt cooldown/minimum interval.
- Configure permitted materials and item categories using verified game data.
- Configure supported animation modes and duration limits.
- Configure inventory-full behavior.
- Inspect attempt counts, material consumption, rewards, failures, and suspicious duplicate requests.
- Configure maintenance/disable windows.
- View audit and transaction history.

Do not add Magic Pop configuration to SMC.

## 36.5 Acceptance tests

- One valid manual attempt yields exactly one authoritative result.
- Auto Play performs the configured number of valid attempts and no more.
- Duplicate/replayed requests do not duplicate rewards or deductions.
- Insufficient materials stop Auto Play cleanly.
- Full inventory follows the configured safe behavior.
- Disconnect/restart recovery neither loses nor duplicates a committed result.
- Fast/skip animation changes presentation only; reward probabilities and server timing remain unchanged.

# 37. Animated RGB Character Names

## 37.1 Player-facing behavior

- Static custom name color mode.
- Animated RGB name mode.
- Smooth RGB transitions.
- Rainbow color sequence.
- Multi-color gradient sequence.
- Configurable color sequence/palette.
- Animated color movement from **right to left** as the default requested direction.
- Optional left-to-right direction.
- Configurable animation speed within safe client-performance limits.
- Configurable animation style (for example, smooth cycle or moving gradient) only where supported by the native renderer.
- Per-character enable/disable.
- Global enable/disable.
- Temporary effects.
- Permanent/unlimited effects where authorized.
- Expiration timestamp and automatic effect removal.
- Persist selected effect across relog.
- Display effects consistently to other players who can see the character.
- Respect player display preferences and accessibility/readability rules.
- Prevent colors/effects from obscuring names, guild tags, titles, or other important text.

## 37.2 Native client implementation

- Audit the original `sro_client` name-label rendering path, font/text drawing, entity name data, visibility updates, and any existing color handling before changing it.
- Implement the effect in the original native client renderer and UI/resource conventions.
- Do not use an external overlay, injected module, DevKit, proxy, memory patch, or runtime hook.
- If per-observer rendering requires protocol metadata, add a version-safe native protocol extension and update both server serialization and client parsing.
- Ensure every observing client receives sufficient authoritative effect metadata to render the same character effect.
- Prefer sending effect parameters/IDs and letting each client render the animation locally, rather than broadcasting per-frame RGB updates.
- If the original font renderer cannot support a requested gradient exactly, document the real limitation and implement the closest native rendering behavior without claiming unsupported fidelity.
- Avoid per-frame network traffic for cosmetic animation.

## 37.3 Server and persistence rules

- Server-authoritative ownership, eligibility, effect unlock, effect type, duration, and expiration.
- Validate effect changes and prevent unauthorized packet requests.
- Persist the selected effect and expiry using the existing character/account model where suitable; add schema only when the audit proves it is required.
- Reconcile expired effects during login and runtime updates.
- Provide a safe default/static fallback when the feature is disabled or a client does not support the extension.
- Do not alter character combat, name identity, guild identity, or gameplay calculations.

## 37.4 CPM management

- Enable/disable RGB name effects globally.
- Enable/disable individual effect types.
- Configure available palettes and presets.
- Configure allowed animation directions; default right-to-left.
- Configure safe speed bounds.
- Configure temporary/permanent eligibility and duration limits.
- Assign/remove effects for authorized administrative use.
- Inspect active effects, owners, and expiration.
- Configure player access/unlock rules if the feature uses rewards, items, Silk, or membership.
- Monitor client/protocol compatibility and rendering errors where observable.

## 37.5 Acceptance tests

- Right-to-left animation is visibly correct in the original client.
- Other nearby clients render the same effect.
- Relog preserves valid effects and expired effects are removed.
- Global disable falls back safely.
- No per-frame network spam or material FPS regression.
- Name readability and normal character labels remain intact.

# 38. Silk Stall System

## 38.1 Player-facing functionality

- Create a Silk Stall using the original client stall experience or a native extension that fits the original UI.
- List eligible items for sale at a Silk price.
- Browse active Silk Stall listings.
- Search/filter by item name, category, degree, seller, and price where data supports it.
- View seller and listing details.
- View listing quantity and remaining availability.
- Buy an item using Silk.
- Display the buyer's available Silk balance.
- Display the total cost before confirmation.
- Require buyer confirmation.
- Require seller confirmation only if the verified transaction design requires it; do not invent an unnecessary second confirmation that can strand funds.
- Cancel an eligible listing.
- Collect proceeds through a safe seller settlement flow.
- View buyer and seller transaction history.
- Show successful and failed transaction results.
- Support listing expiry and safe cleanup.

## 38.2 Transaction and economy integrity

- Audit the actual vSRO 1.188 stall/trade implementation and the real Silk balance source before designing this feature.
- Use the existing authoritative Silk currency/account storage and the actual item ownership/allocation path.
- Do not create an unrelated parallel Silk balance.
- Implement an atomic transaction/escrow model appropriate to the actual database and runtime architecture.
- Validate seller ownership, item slot, quantity, listing state, buyer balance, price, fee, and inventory capacity at purchase time.
- Lock or otherwise serialize competing purchases of the same listing.
- Prevent duplicate purchase, duplicate settlement, item duplication, lost items, and lost Silk.
- Use idempotency keys/request IDs and durable transaction states for disconnect/restart recovery.
- Define and test behavior for buyer disconnect, seller disconnect, listing cancellation, expiry, server crash, and failed inventory allocation.
- Never debit a buyer without a recoverable item-delivery/settlement state.
- Never remove a seller's item without a recoverable refund/delivery state.
- Apply only configured fees and disclose them before confirmation.

## 38.3 CPM management

- Enable/disable Silk Stall.
- Configure minimum/maximum listing price and quantity within validated bounds.
- Configure transaction fees where approved.
- Configure allowed item categories and excluded item types.
- Configure listing duration and maximum active listings.
- Configure account/character restrictions and cooldowns.
- Inspect active listings, completed transactions, cancellations, expirations, and pending settlements.
- Search transaction history and identify failed/recoverable settlements.
- Apply audited administrative cancellation/refund/reconciliation actions.
- Configure maintenance mode and emergency disable behavior.

Do not manage Silk Stall from SMC.

## 38.4 Acceptance tests

- Valid buyer purchase transfers exactly one listing's item quantity and correct Silk amount.
- Concurrent buyers cannot purchase the same remaining quantity twice.
- Insufficient Silk and full inventory are rejected without loss.
- Seller cancellation and listing expiry do not strand or duplicate assets.
- Disconnect and GameServer restart at each transaction stage recover exactly once.
- Buyer/seller histories reconcile with the actual item and Silk ledger.

# 39. Reverse Scroll — Move to Party Member

## 39.1 Player-facing functionality

- Add a **Move to Party Member** selection to the appropriate Reverse Scroll UI.
- Display eligible current party members.
- Show character name and relevant supported status fields.
- Show online/offline status where meaningful; offline members cannot be selected for immediate movement.
- Show the target's current region/location only if permitted by the game's privacy and party rules.
- Select a party member from a native list instead of requiring manual name entry.
- Show the destination/target and any applicable cost or restrictions before confirmation.
- Display success, cooldown, or server rejection reason.
- Cancel before submitting the operation.

## 39.2 Server-side validation

- The server resolves the target's actual current position; never trust a client-supplied target coordinate.
- Validate the target is online and is a member of the requester's current party at execution time.
- Revalidate party membership after any queue/delay and immediately before teleport.
- Validate source/target regions, region links, blocked areas, event/dungeon instances, level/quest conditions, and any original vSRO 1.188 teleport restrictions.
- Validate combat, trade, stall, transport, job, death, teleport, and other restricted states according to actual source rules and the approved feature policy.
- Validate cooldowns and scroll ownership/consumption.
- Support optional target acceptance only if the user-facing design and server rules explicitly require it.
- Consume the Reverse Scroll only after the server has committed a valid successful move, unless the verified original game rule requires another safe sequence.
- If the target leaves the party, goes offline, changes region, or becomes ineligible before execution, reject safely without consuming the scroll.
- Use the existing authoritative teleport/movement service; do not set raw coordinates as a shortcut.

## 39.3 CPM management

- Enable/disable party-member movement.
- Configure cooldown and allowed scroll types.
- Configure allowed/blocked regions and instance rules.
- Configure combat/trade/stall/job restrictions.
- Configure optional target acceptance if implemented.
- Configure consumption policy only within rules approved for the feature.
- Inspect usage, rejections, and abuse/rate-limit events.

## 39.4 Acceptance tests

- Valid online party member can be selected and reached using the authoritative teleport service.
- Non-party, offline, or changed party target is rejected.
- Blocked region/state is rejected.
- Failed/rejected action does not consume the scroll under the configured success-only policy.
- Replayed request cannot cause multiple teleports or multiple scroll deductions.

# 40. Native GM Command Runtime & In-Game GM UI Panel

## 40.1 Existing GM Console defect — mandatory investigation

The current user-reported defect is: while using the original GM console inside the original `sro_client`, attempting to spawn **any item** produces no visible result. Treat this as a reproducible existing defect, not as proof of a particular root cause.

Before adding a new UI, trace the full existing command path:

1. Original client GM console input and command parser.
2. Command-name/argument parsing and validation.
3. Client-side command dispatch.
4. Packet construction and serialization, if the command is networked.
5. GameServer packet receive and dispatch.
6. GM authorization and permission checks.
7. Actual item lookup using the correct vSRO 1.188 reference data.
8. Item creation/allocation and inventory or ground-spawn logic.
9. Inventory capacity, target validity, and world visibility.
10. Server response/acknowledgement and client display.
11. Logs, error paths, and silent rejection conditions.

Use a real, reproducible item-spawn test case with a known valid item from the project's own vSRO 1.188 data. Do not guess command syntax, packet opcode, item ID, database field, or handler name. Verify each against the source.

Record the exact failure point and evidence. Fix the original execution path before exposing the action in the new GM UI. Do not hide a broken backend with a new button.

## 40.2 Shared GM action service

Create or extend a single server-authoritative GM action service/registry. It must be usable by:

- The original GM console, retained for compatibility where appropriate.
- The new native in-game GM UI Panel.
- Authenticated administrative operations from `OpenVSRO.ControlPanel.exe` where applicable.

All three surfaces must call the same validated backend operation rather than implementing separate versions of item spawning, teleport, character editing, or other gameplay logic.

Each action must define:

- Stable action ID and human-readable name.
- Description and category.
- Required role/permission.
- Required and optional parameters with types/ranges.
- Target-selection requirements.
- Server-side validation.
- Runtime execution owner.
- Expected result payload.
- Failure/rejection codes.
- Idempotency/replay policy.
- Audit fields.
- Tests.

Do not expose an action in the UI as available/working unless its backend handler is implemented and verified. A command that is unsupported must be clearly marked unsupported rather than returning fake success.

## 40.3 Native In-Game GM UI Panel

Convert the GM's primary in-game workflow from manually typing commands into a native management panel inside the original `sro_client`.

- Use only the existing original Silkroad client UI framework and original client source.
- Do not use ImGui in production, DevKit, injected DLLs, hooks, proxies, external overlays, or a separate UI process for the in-game panel.
- Open/close the panel through an authorized native client UI entry point or key/menu action consistent with the source architecture.
- Check GM permissions on the server for every operation; hiding a button is not authorization.
- Keep the existing console available only as a compatibility/debug path if the project requires it. The GM must not need to type commands manually to use the panel.

### Required GM UI sections

**Dashboard**
- Current GM character and permission summary.
- Server/region context where available.
- Recent action results.
- Pending/failed action indicators.
- Quick links to authorized modules.

**Item Manager**
- Search by item name and ID using actual vSRO 1.188 reference data.
- Category/degree filters where valid.
- Item icon/description preview where original client assets support it.
- Select target character or self.
- Give item.
- Spawn item on ground where supported.
- Remove item where authorized.
- Quantity and valid item options.
- Plus/blue/attribute/socket options only where supported by actual item allocation APIs.
- Inventory capacity and item validity feedback.
- Confirmation for destructive actions.

**Player Manager**
- Online player search/list.
- Character inspection within permission limits.
- Level and progression view.
- HP/MP view.
- Position/region view.
- Inventory/equipment inspection where authorized.
- Heal/revive.
- Disconnect.
- Mute/unmute.
- Ban/unban where such moderation is implemented and authorized.
- Teleport to player.
- Summon/move player to GM where supported.
- View relevant party/guild/job state.

**Character & Economy Actions**
- Edit level/SP/stats only when explicitly permitted and implemented through safe runtime services.
- Give/remove Gold and supported currencies.
- Give Silk only through the verified authoritative Silk/account transaction service and explicit permission.
- Apply/remove supported effects or buffs.
- Never write directly to SQL to modify online runtime state.

**World & Gameplay Actions**
- Teleport to valid locations.
- Recall/move eligible players.
- Spawn/despawn supported monsters or Uniques.
- Inspect Unique/world status.
- Send global, region, party, guild, or private notices where supported.
- Start/stop/pause supported events when authorized.
- Inspect or manage supported party/guild operations.
- Execute supported feature-specific live actions.

**Command Manager**
- Search supported actions.
- Browse by category.
- Read descriptions and parameter help.
- Select target and parameters using native controls.
- Execute.
- Display actual server result and reason on failure.
- Recent history and favorites where appropriate.
- No raw command is required for ordinary operations.

**Action History**
- Timestamp.
- GM identity.
- Action ID/name.
- Target.
- Validated parameters with sensitive data excluded.
- Result.
- Rejection/failure reason.
- Correlation/request ID.

## 40.4 GM permissions and security

- Role-based permission groups.
- Per-module view permissions.
- Per-action execution permissions.
- Per-target restrictions.
- Separate permissions for destructive actions and economy/currency edits.
- Server-side authorization on every request.
- Rate limits for sensitive and repeated operations.
- Confirmation for destructive/high-impact actions.
- Idempotency and replay protection.
- Audit logging that cannot be bypassed by client UI manipulation.
- Never trust a client-provided GM flag, character name, item ID, currency balance, or target coordinate without server-side validation.

## 40.5 CPM management of GM operations

`OpenVSRO.ControlPanel.exe` must manage:

- GM accounts/roles/permission groups.
- Per-action permissions.
- Action registry availability and feature gates.
- Global enable/disable for supported GM action categories.
- Action history and audit search.
- Failed action inspection.
- Safe administrative correction workflows where implemented.
- Configuration for allowed action limits and rate limits.

The in-game panel is an execution interface; CPM is the central administration and permission-configuration surface. Both call the same GameServer action service.

## 40.6 Acceptance tests

- Reproduce and fix the original item-spawn defect with a valid vSRO 1.188 test item.
- Confirm parser/packet/handler/allocator/response path at each stage.
- GM can spawn/give a valid item through the new native panel.
- Unauthorized character cannot execute the same action by forging a request.
- Invalid item, invalid target, full inventory, and invalid parameters return meaningful errors.
- Replayed request does not duplicate the item.
- Client disconnect during an action does not cause duplicate or lost item allocation.
- Action is recorded in audit history.
- Original console and new panel use the same backend action implementation.

# 41. Standalone CPM — Complete Feature & AI Administration

This domain clarifies and expands existing Domain 34. It is mandatory and is specifically a **desktop executable**, not SMC.

## 41.1 Global CPM requirements

- Deliver `OpenVSRO.ControlPanel.exe` as a standalone Windows desktop application.
- CPM must connect to the actual OpenVSRO management endpoint and show authoritative GameServer state.
- CPM must remain optional for GameServer runtime operation.
- Server-native AI, offline AutoBot, schedules, events, and ongoing gameplay must continue if CPM is closed or disconnected.
- CPM must support authentication, role-based permissions, server selection where applicable, connection status, reconnect, health status, and safe operation timeouts.
- CPM must not directly mutate online character rows as a replacement for GameServer operations.
- Configuration changes must use validated management APIs/services and be persisted using the appropriate server/database path.
- Clearly distinguish `Saved`, `Pending Apply`, `Applied`, `Requires Restart`, `Failed`, and `Unknown` states.
- Do not display success until the server confirms the result.
- Provide audit trail, configuration versioning, rollback where safe, export/import with validation, and backup/restore guidance.

## 41.2 Feature registry

Every feature in the original 35 domains, the AI ecosystem, and Domains 36–40 must be represented in a central feature registry.

Each feature record must include:

- Stable feature ID.
- Name and category.
- Description.
- Current source-audit status.
- Enabled state.
- Runtime health/status.
- Config schema/version.
- Dependencies and prerequisite features.
- Permissions.
- Configuration/persistence owner.
- Live-apply/restart requirement.
- Supported administrative actions.
- Error/status reporting.
- Audit/history linkage.
- Tests and completion evidence.

New features must include their CPM management integration as part of the same implementation task, after the backend feature is functional.

## 41.3 CPM modules

In addition to all AI sections already specified in the base prompt, provide management modules for:

- Core server configuration and feature registry.
- AI population and AI character lifecycle.
- AI behavior profiles and scheduler.
- Native AI party and role composition.
- Mercenary contracts and personal Taxi.
- Player AutoBot and Cloud Offline AutoBot.
- Alt/character manager and safe character control ownership.
- AI economy and market activity.
- Job AI and caravans.
- Magic Pop and Auto Play.
- Magic Pop animation policy.
- Animated RGB name effects.
- Silk Stall and transaction reconciliation.
- Reverse Scroll party-member movement.
- Native GM actions and GM permission management.
- Original client feature/menu configuration.
- Events, Unique/Boss, quests, dungeons, achievements, seasons, rewards, attendance, rankings, guilds, territories, crafting, gathering, collection, mail, notifications, and scheduler from the existing catalog.

## 41.4 Live versus restart-required configuration

For every setting, declare whether it is:

- Safely live-applicable.
- Live-applicable after validation and coordinated refresh.
- Applied at next character/session load.
- Applied at next server/zone restart.
- Requires full GameServer restart.

Never pretend every setting can be live-reloaded. The GameServer must explicitly acknowledge the effective version and activation state.

## 41.5 CPM acceptance tests

- Build a Release `OpenVSRO.ControlPanel.exe`.
- Launch and connect without SMC.
- Read actual server status and feature states.
- Change a permitted setting and verify the GameServer applied/persisted it.
- Reject unauthorized changes.
- Close CPM and verify AI/world runtime continues.
- Reopen CPM and verify actual current state is reloaded.
- Simulate a connection interruption and verify no false success or duplicate operation.
- Verify audit entries and configuration history.

---

# C. CROSS-SYSTEM INTEGRATION CONTRACT

Every feature above must be integrated into the same OpenVSRO vSRO 1.188 architecture and the existing AI/system catalog.

## C.1 Source and dependency evidence

For every new feature and each subfeature, record:

- Actual source file/project/function evidence.
- Existing behavior and test evidence.
- What is native and reusable.
- What is missing, broken, or incompatible.
- Required GameServer changes.
- Required client source changes.
- Required packet/protocol changes.
- Required Media.pk2/resource changes.
- Required SQL tables/columns/procedures/indexes/triggers, if any.
- CPM screens and operations.
- Native in-game player/GM UI changes.
- Security, ownership, concurrency, and performance considerations.
- Acceptance tests and observed results.

Use the source status values already required by the base prompt: `EXISTS_AND_VERIFIED`, `EXISTS_BUT_INCOMPLETE`, `EXISTS_BUT_BROKEN`, `NOT_IMPLEMENTED`, `REQUIRES_REFERENCE_VERIFICATION`, and `NOT_REQUIRED_WITH_JUSTIFICATION`.

## C.2 No UI-only implementation

- A CPM page is not implementation.
- A client window is not implementation.
- A visible GM button is not proof that its command works.
- A feature is complete only after server-side behavior, persistence where required, client integration where required, authorization, recovery, and end-to-end tests pass.
- Do not create controls for backend operations that do not exist. Hide or clearly mark unavailable capabilities until implemented.

## C.3 One authoritative backend

- GameServer owns gameplay decisions, live world state, AI execution, player control ownership, GM action validation, item/currency operations, teleport legality, and reward issuance.
- SQL Server stores durable state and transaction records according to the existing architecture.
- `OpenVSRO.ControlPanel.exe` is the standalone admin client.
- Original `sro_client` contains the player-facing UI and native GM UI.
- SMC is not part of this feature-management architecture.
- CPM and in-game UI must not duplicate game rules; they submit validated requests to shared server-side services.

## C.4 Database safety

- Inspect the actual vSRO 1.188 databases and existing stored procedures before migrations.
- Use additive, versioned, reversible migrations.
- Use isolated audit/development databases for tests.
- No active production database mutation during development.
- Use transactions, unique constraints, concurrency controls, and idempotency for item, Silk, Gold, reward, contract, and configuration operations.
- Add triggers only when justified by verified native architecture; do not create redundant triggers/tables to satisfy a checklist.

## C.5 Native client build environment

The user-provided DirectX SDK library location for compiling the original client is:

`E:\OpenVSRO-backups\OpenVSRO\ThirdParty\dxsdk`

Before building, verify that this path exists in the active build environment and inspect the actual project include/library configuration. Do not silently replace it with another SDK path. Document any required environment variable, include path, library path, architecture, compiler version, and build command. If the project tree has moved, report the mismatch and identify the verified current path rather than guessing.

Use the original client build system and toolchain requirements already documented by the project. Do not introduce ImGui, DevKit, injection, hooks, proxies, external overlays, or an external player bot.

## C.6 Updated implementation order

Keep the base AI phases and gates. Integrate the additional feature work in this order:

1. Audit existing GM console and prove the item-spawn failure point; create the shared server-authoritative GM action registry design, but do not prioritize the GM UI over core AI runtime.
2. Implement and test Native AI Character Runtime.
3. Implement actual combat, navigation, progression, inventory, loot, persistence, and recovery.
4. Implement and prove the real player Offline AutoBot lifecycle and reconnect safety.
5. Implement party/mercenary/taxi/economy/job and broader AI ecosystem.
6. Implement Magic Pop Auto Play and cosmetic animation controls, RGB name effects, Silk Stall, and Reverse Scroll party movement as backend-first feature slices.
7. Implement the shared GM action runtime and repair the original GM item command path; then deliver the native in-game GM UI Panel.
8. Deliver CPM modules for all implemented features, including the AI ecosystem and all new feature domains, as a standalone `OpenVSRO.ControlPanel.exe`.
9. Complete original-client native player UI, protocol, Media.pk2 work, and DXSDK build validation as required by each feature.
10. Run complete end-to-end, security, recovery, and performance tests.

This order does not permit postponing cataloging or dependency analysis. Feature Catalog, Dependency Matrix, Database Matrix, Client Capability Matrix, and protocol analysis must be produced before implementation of each related module. It does prevent building a large management UI before real backend functionality exists.

---

# D. FINAL ACCEPTANCE / DEFINITION OF DONE

The merged project is not complete until all of the following are true:

1. All original AI Players and Living World requirements remain in scope.
2. The real native AI actor runtime works in the actual OpenVSRO vSRO 1.188 GameServer.
3. The real player Offline AutoBot continues after the client and user's computer are off, with correct control transfer, persistence, reconnection, and restart recovery.
4. AI combat, navigation, progression, inventory, party cooperation, mercenaries, Taxi, economy, job, and supported world activities use actual authoritative gameplay logic.
5. Magic Pop Auto Play works with correct server-side reward and material rules; reduced animation time affects presentation only.
6. RGB animated names render natively in the original client, defaulting to right-to-left, and are visible consistently to other observing clients.
7. Silk Stall performs real, atomic Silk/item transactions with no duplication or loss.
8. Reverse Scroll can select and move to an eligible current party member using server-authoritative validation.
9. The original GM item-spawn failure is traced and fixed; the same shared backend serves the legacy console and native GM UI.
10. The in-game GM UI Panel works inside the original `sro_client` using native controls and server-side permissions.
11. `OpenVSRO.ControlPanel.exe` is a working standalone desktop application that manages the AI ecosystem and all applicable features without SMC.
12. GameServer gameplay and AI continue when CPM is closed.
13. All applicable database migrations, client/protocol/resource changes, permissions, audit logs, recovery, and automated tests are complete.
14. Build outputs and runtime test evidence are supplied. Do not claim a feature complete based only on compilation, screenshots, database objects, or UI controls.

**Final objective:** one native OpenVSRO vSRO 1.188 gameplay ecosystem, one authoritative GameServer runtime, a standalone `OpenVSRO.ControlPanel.exe` for administration, original `sro_client` player UI plus native in-game GM UI, persistent server-side AI gameplay, and no SMC management dependency.

---

# E. MANDATORY vSRO DATABASE BACKUP FORENSIC AUDIT

This section is a mandatory project requirement. The agent must not treat the `.bak` files as optional reference material or inspect only a few familiar tables. The actual vSRO database backups are part of the authoritative project specification and must be fully inventoried, safely restored to isolated audit databases, extracted, catalogued, and mapped to the real OpenVSRO server and original client source.

## E.1 Audit objective

Perform a complete, evidence-based audit of every relevant vSRO SQL Server `.bak` backup available to the project. Understand and document:

1. What databases and backup sets are present.
2. Every database schema object and its exact definition.
3. The purpose and actual behavior of each table, column, view, stored procedure, function, trigger, constraint, index, type, synonym, and other relevant database object.
4. Which server source projects, classes, functions, and runtime paths read or modify each database object.
5. Which client features, packets, UI elements, Media.pk2 resources, and reference-data lookups correspond to that database functionality.
6. Which objects are active, legacy, unused, orphaned, duplicated, broken, or still unverified—and the evidence supporting that classification.
7. What database work each proposed feature actually needs, what native objects it can reuse, and how any required database extension must follow the existing vSRO database conventions.

The output must be a usable database engineering knowledge base, not merely a list of table names or a screenshot of SSMS Object Explorer.

## E.2 Locate and inventory all backups before implementation

Search the complete OpenVSRO project tree and its relevant parent/backup/reference folders for database artifacts, including:

- `*.bak` and `*.trn`.
- Database scripts such as `*.sql`.
- Schema/data packages such as `*.bacpac` and `*.dacpac`.
- Database files such as `*.mdf` and `*.ldf` where present.
- Existing schema exports, object inventories, migration scripts, and database documentation.

Do not assume a fixed backup filename or a fixed database count. Discover and record the actual files and paths. Do not silently select one backup and ignore the others.

For every discovered backup, record:

- Exact source path and filename.
- File size and SHA-256 hash.
- Backup media/set metadata.
- Database name recorded in the backup.
- Backup type and backup-set position.
- Backup start/finish timestamps when available.
- Source SQL Server version/build metadata when available.
- Database compatibility level, collation, recovery model, and other discoverable database settings after restore.
- Logical data and log file names from the backup.
- Whether the backup has checksum information, encryption, compression, or other restore prerequisites.
- Verification outcome and any warning/error.

Use SQL Server-native backup inspection such as `RESTORE HEADERONLY`, `RESTORE FILELISTONLY`, and `RESTORE VERIFYONLY` as appropriate for the installed SQL Server version. Inspect every backup set position inside a media file; one `.bak` may contain more than one backup set. Do not assume the first backup set is the only one.

Do not edit, overwrite, rename destructively, or otherwise mutate the source backup. Preserve the source files. Keep an immutable copy or record the hash before any handling.

## E.3 Safe restore policy — never restore over production

- Restore every usable backup set needed for the audit into clearly named, isolated audit databases on a development/audit SQL Server instance.
- Use unique audit database names that identify source database, backup set, and audit purpose.
- Restore data/log files to isolated audit paths with unique physical filenames.
- Never use `WITH REPLACE` against a production database. Never point restored MDF/LDF files at active production files.
- Never attach or restore into an active OpenVSRO database name.
- Do not run schema migrations, cleanup scripts, repair scripts, or write tests against the original `.bak` or a production database.
- Validate each restored audit database with appropriate integrity checks, including `DBCC CHECKDB` where the environment permits.
- Do not change source database compatibility level, collation, schema, data, or configuration merely to make an audit query work. Record limitations and use version-compatible inspection methods.
- Identify the SQL Server engine version required by the backup. A backup from a newer SQL Server version may not be restorable to an older engine. Report this as a compatibility blocker instead of modifying the backup or guessing.
- If a backup is encrypted and the certificate/key is unavailable, record the exact requirement and mark the backup blocked. Do not claim its contents were audited.
- If a backup is corrupt, incomplete, missing a log chain, or cannot be restored, preserve it and report the exact error and the minimum missing artifact needed.
- If no `.bak` is found, do not claim a full backup audit. Report all searched paths, identify which alternative schema sources were available, and mark database-dependent implementation decisions as blocked pending the real backup.

## E.4 Extract the complete database object inventory

For every restored user database, inventory all applicable objects. Do not limit extraction to tables and stored procedures.

### Tables and data structure

For every table, extract:

- Database and schema name.
- Exact object name.
- Object type and description/extended properties.
- Column ordinal, exact column name, SQL type, length, precision, scale, collation, nullability, identity properties, computed definition, rowversion/timestamp status, default constraint, check constraint, and extended properties.
- Primary key, unique constraints, foreign keys, referenced tables/columns, and delete/update actions.
- All indexes, included columns, key order, filters, uniqueness, disabled/hypothetical state, and relevant storage options.
- Triggers and their enabled/disabled state.
- Partitioning, compression, and special storage details where applicable.
- Row counts and a data profile (null rates, key distributions, representative non-sensitive values, and other useful statistics).
- Whether the table is a reference/configuration table, live character-state table, transaction/log table, staging/queue table, or an unknown category. Base the classification on evidence.

Do not infer a table's purpose from its name alone. Inspect its data shape, relationships, server source references, procedures, triggers, and client/resource relationships.

### Programmability and database logic

Extract the full available definitions and metadata for:

- Stored procedures.
- Views.
- Scalar, inline table-valued, and multi-statement table-valued functions.
- DML and DDL triggers, including database-level triggers where applicable.
- Synonyms.
- User-defined data types and table types.
- Sequences.
- SQL CLR assemblies and CLR routines, if present.
- XML schema collections.
- Partition functions and partition schemes.
- Full-text catalogs/indexes and other specialized database objects when present.
- Database-scoped settings and relevant configuration.
- Schemas, users, database roles, role memberships, and permissions, while redacting secrets and credentials from reports.

For every stored procedure and function, document its parameters, defaults, output parameters, result sets where discoverable, objects read, objects written, transaction behavior, error handling, dynamic SQL, and callers/call sites found in source.

If a module definition is encrypted or unavailable, mark it `DEFINITION_UNAVAILABLE`; do not invent its behavior. Search source code, deployment scripts, version-control history, and runtime evidence for a legitimate definition or usage clue, and report the remaining uncertainty.

### Relationships and hidden side effects

Inspect and document:

- Foreign-key relationships and untrusted/disabled constraints.
- Trigger-driven writes and cascades.
- Stored-procedure-to-procedure calls.
- View/function dependencies.
- Cross-database references.
- Synonym targets.
- Dynamic SQL object references.
- SQL Agent jobs and schedules if the relevant `msdb` backup or server-level artifacts are available.
- Any external job, scheduler, service, or application that writes to the database, where evidence exists.

Do not label an object unused merely because a simple text search finds no reference. Dynamic SQL, indirect procedure calls, triggers, jobs, and external services can hide dependencies.

## E.5 Extract and understand data — not only schema

The audit must inspect actual data sufficiently to identify each table's role and relationships.

- Produce exact or clearly labelled estimated row counts for every table; state the method used.
- Profile reference/configuration tables and extract their full contents where practical and safe, preserving keys and relationships.
- Identify reference-data families such as item, skill, monster, region, teleport, NPC, character class, level, shop, drop, spawn, quest, and other vSRO definitions **only when those objects are actually present**.
- Identify runtime data families such as character state, inventory, skills, masteries, parties, guilds, jobs, stalls, storage, logs, and account state **only when actually present**.
- Map parent/reference records to their dependent/runtime records.
- Identify sentinel values, service flags, type codes, item/object categories, status codes, enum-like integer fields, and other coded values by inspecting data and source usage.
- Find orphan rows, invalid references, duplicate keys, inconsistent relationships, unusual null patterns, suspicious default values, and other integrity anomalies. Classify each finding as confirmed, suspected, or requiring runtime verification.
- Create representative data samples only for non-sensitive data. For sensitive account, credential, password-hash, token, private-key, or personal data, document schema and aggregate statistics while redacting values.
- Do not place live credentials, password hashes, secrets, access tokens, or personal player records into generated Markdown, CSV, logs, or version control.
- Preserve the complete restored audit database as the source of truth for all rows. A report export is not a substitute for retaining the isolated restored database.
- Create a data-extraction coverage record for **every table**. No table may be silently skipped: classify it as `FULL_REFERENCE_DATA_EXPORTED`, `FULL_NON_SENSITIVE_DATA_EXPORTED`, `RETAINED_IN_RESTORED_AUDIT_DB_AND_PROFILED`, or `REDACTED_FOR_SENSITIVE_DATA` with the reason, row count, extraction location (if applicable), and verification result.
- Fully export static/reference/configuration tables and other non-sensitive datasets where practical, preserving keys and relationships. For large mutable operational tables, keep every row available in the isolated restored audit database, profile the complete table, and create controlled samples/aggregates instead of copying private player/account data into source control. If a full logical data export is needed for a controlled audit archive, store it outside the source repository with restricted access and document its hash and completeness.
- For sensitive tables, extract complete schema and relationship metadata, row counts, aggregate distributions, and redacted representative samples; never publish credential hashes, tokens, private keys, or personal account data in generated reports.
- Validate export completeness using row counts, key counts, checksums or other safe reconciliation methods. Record any table for which the export could not be validated.

For each table family, explain what business/gameplay state it represents, when rows are created/updated/deleted, which components own those changes, and how related records remain consistent.

## E.6 Trace every database object to the actual OpenVSRO server source

The database audit and source audit must be performed together. Search the complete relevant source tree, including the actual vSRO 1.188 GameServer, ShardManager, login/agent/gateway or related server projects that exist in this repository, native client, existing management applications, and all database-access/data-layer projects.

Search for and catalogue:

- Connection strings and database selection/configuration.
- Database access wrappers, connection factories, repositories, query helpers, and transaction helpers.
- Every stored-procedure invocation.
- Inline SQL statements and dynamically constructed SQL.
- Table/view/function references.
- Bulk-load and reference-data initialization paths.
- Database-driven configuration reads and cache refreshes.
- Persistence/save/load paths for characters, items, inventory, skills, masteries, parties, guilds, jobs, events, and world state.
- SQL error handling, retry behavior, transaction boundaries, and connection/thread ownership.

For each relevant call site record the source project, file path, line/function/class (or the closest reliable symbol), caller chain, SQL object, operation type (`READ`, `INSERT`, `UPDATE`, `DELETE`, `EXECUTE`, `BULK`, or `UNKNOWN`), parameters, result handling, and gameplay purpose.

Trace the full path wherever possible:

`Client Request / Server Event → Packet Handler or Runtime Entry → Gameplay Service → Data Access Call → Stored Procedure / SQL Statement → Tables, Views, Functions and Trigger Side Effects → Server Result / Client Packet Response`.

Do not stop at finding the procedure name. Read the procedure definition and determine its actual downstream table effects. If code writes directly to a table, record that too. If a table is changed indirectly by a trigger or another procedure, record the indirect path.

Use source-level evidence and, where available, safe development-environment SQL tracing/Extended Events/Profiler evidence to verify actual runtime calls. Runtime tracing must use an isolated development server/database and must not capture or publish credentials or sensitive values.

## E.7 Trace database-backed behavior to the original sro_client and Media.pk2

Audit the original vSRO 1.188 client source and available Media.pk2/resource files alongside the database.

- Verify whether the client accesses SQL Server directly or receives all game data through server packets; do not assume either behavior.
- Identify the client's packet handlers, entity/item/skill/NPC/region/quest UI, name rendering, inventory, stall, Magic Pop, teleport, party, guild, and other relevant client systems.
- Map database reference IDs and definitions to the corresponding client-side media/resource records where applicable.
- Identify which values originate from server database rows, which are compiled into client code, which are stored in Media.pk2, and which are transmitted through packets.
- Map relevant reference records to client resource paths, text labels, icon/model identifiers, UI resources, and localization entries when the evidence supports the mapping.
- Identify mismatches between database reference data and client resources, including missing IDs, invalid resource references, unsupported object types, or incompatible field assumptions.
- Document any required Media.pk2 additions/changes and the exact source/client implications.
- Do not make the client the authority for item creation, currency, rewards, permissions, teleport legality, AI state, or other server-owned decisions.

For every feature that has a client surface, build a traceable relationship between the client UI action, request/packet, server handler, database objects used by that server path, and the response/rendering path.

## E.8 Build a complete cross-layer dependency map

Create a cross-reference catalog that links each database object to its server/client usage and each proposed feature to the database objects it actually needs.

At minimum, classify each database object as one or more of:

- `SERVER_READ`.
- `SERVER_WRITE`.
- `SERVER_PROCEDURE_CALL`.
- `TRIGGER_SIDE_EFFECT`.
- `CLIENT_REFERENCE_DATA`.
- `MEDIA_RESOURCE_MAPPING`.
- `CPM_CONFIGURATION`.
- `LEGACY_OR_POSSIBLY_UNUSED`.
- `EXTERNAL_OR_UNKNOWN_OWNER`.
- `UNVERIFIED`.

For every feature, create the dependency chain:

`Feature ID → Client UI / CPM Operation → Packet or Management API → GameServer Handler / Gameplay Service → Stored Procedure or Data Access → Tables / Views / Functions / Triggers → Persisted State → Response / Replication`.

If a layer is not applicable, explicitly state `NOT_APPLICABLE` with a reason. Never leave the layer blank and never invent an object merely to fill the matrix.

Maintain these linked deliverables:

1. Database backup inventory.
2. Database restore and integrity report.
3. Complete schema/object catalog.
4. Table/column data dictionary.
5. Stored procedure/function/view/trigger catalog.
6. Table relationship and dependency diagram.
7. Server-source-to-database call-site map.
8. Client/protocol/Media.pk2-to-reference-data map.
9. Data integrity and anomaly report.
10. Existing database naming/style guide.
11. Existing database access and transaction pattern guide.
12. Feature-to-database impact matrix.
13. Legacy/orphan/unknown object review list.
14. Database migration and rollback plan.

## E.9 Required audit output layout

Place the durable audit documentation in a clearly named repository location, preferably adapting to an existing documentation convention rather than creating a duplicate documentation tree. If no convention exists, use:

```text
docs/
  audit/
    database/
      00-backup-inventory.md
      01-restore-and-integrity-report.md
      02-database-object-catalog.csv
      03-table-column-data-dictionary.csv
      04-procedure-function-view-trigger-catalog.csv
      05-database-relationship-map.md
      06-server-source-database-map.csv
      07-client-protocol-mediapk2-database-map.csv
      08-data-integrity-findings.md
      09-vsro-database-style-guide.md
      10-database-access-and-transaction-patterns.md
      11-feature-database-impact-matrix.csv
      12-legacy-orphan-unknown-objects.csv
      13-migration-and-rollback-policy.md
    extracted/
      schema/<database-name>/...
      reference-data/<database-name>/...
      reports/<database-name>/...
```

The output format can be adapted if the repository already has an established equivalent. Do not create duplicate reports in several locations.

For schema extraction, preserve executable SQL definitions and exact object names. Keep one object per script or use the repository's established extraction format. Include database/schema/object headers and extraction timestamp/tool version. Keep large reference-data exports separate from explanatory documentation.

Do not export secrets or sensitive account data. Record redaction and omission policies in the report.

## E.10 Database audit completion gate

The database audit is not complete until:

- Every discovered `.bak` and backup-set position is inventoried.
- Every restorable relevant database has an isolated restored audit copy.
- Restore and integrity outcomes are documented.
- Every object category present in the database has been catalogued.
- All table definitions, relationships, and programmable object definitions that are available have been extracted.
- Data profiles and reference data have been examined sufficiently to explain actual purpose and dependencies.
- Database access call sites in the server source have been mapped.
- Relevant client/protocol/Media.pk2 relationships have been mapped or explicitly marked not applicable with evidence.
- Unknown, encrypted, dynamic, external, orphaned, and unverified areas are explicitly listed.
- The vSRO database style guide is derived from the actual backup/source, not invented from generic SQL conventions.
- The feature-to-database impact matrix exists and is used for implementation planning.

A table inventory alone, a few stored-procedure searches, a generated ERD with no source mapping, or a successful restore alone does not satisfy this gate.

---

# F. MANDATORY DATABASE DESIGN CONTRACT FOR EVERY NEW FEATURE OR SYSTEM

This contract applies to every feature in Domains 1–41, every AI subsystem, all new living-world systems, all GM/CPM actions, and every future feature added after this document. Database analysis is a required part of feature design—not a cleanup task to perform after coding.

## F.1 Database impact assessment before implementation

Before writing code for a feature, the agent must inspect the database audit artifacts and trace the relevant existing server source and client behavior. Then create a feature-specific Database Impact Record containing:

- Stable Feature ID and feature name.
- Required gameplay state and authoritative owner.
- Existing tables, columns, procedures, views, functions, triggers, reference data, and indexes involved.
- Exact evidence for each dependency.
- Existing source read/write paths and transaction boundaries.
- Whether the feature can be implemented using existing native objects without schema changes.
- If changes are required, the exact new or altered object and why existing objects are insufficient.
- Data lifecycle: create, read, update, delete, expiry, cleanup, retention, and recovery.
- Required keys, constraints, relationships, indexes, defaults, and concurrency controls.
- Stored-procedure or direct-query requirements consistent with existing patterns.
- Runtime caching/refresh and multi-server ownership considerations where applicable.
- Migration, rollback, seed, and test requirements.
- Sensitive-data classification and permissions.
- Whether the feature's client or CPM requires a new field, packet payload, response, or status representation.

Use one of these explicit conclusions:

- `REUSE_EXISTING_OBJECTS` — existing native database structure is sufficient.
- `EXTEND_EXISTING_OBJECTS` — a minimal backward-compatible extension is required.
- `ADD_NEW_OBJECTS` — new objects are required because no appropriate native structure exists.
- `NO_DATABASE_CHANGE` — the feature is runtime-only or client-presentation-only and durable database changes are not required.
- `BLOCKED_PENDING_DATABASE_EVIDENCE` — required backup/object definition/data is missing or unavailable.

Every conclusion must include evidence and reasoning.

## F.2 Preserve the actual vSRO database style exactly

The agent must derive and follow the conventions observed in the restored vSRO 1.188 databases and their existing source scripts. Do not impose generic naming or a preferred ORM/schema pattern over the original project.

Match the verified conventions for:

- Database names and boundaries.
- Schema ownership and use (for example, `dbo` only if that is what the relevant database actually uses).
- Table, column, primary-key, foreign-key, index, view, function, trigger, and stored-procedure naming.
- Prefixes/suffixes and capitalization.
- Identity versus application-assigned keys.
- Numeric types, string lengths, Unicode/non-Unicode choices, date/time representation, bit/status fields, and nullability.
- Default values, sentinel values, service/type flags, and enum encoding.
- Foreign-key design and whether relationships are enforced in the database or managed by existing server logic.
- Index naming and clustered/nonclustered strategy.
- Stored-procedure parameter naming, ordering, types, return codes, output parameters, and result-set style.
- Transaction ownership and transaction boundaries.
- Error handling, return conventions, logging, and retry patterns.
- SQL formatting and script organization when an established convention exists.
- Compatibility level and the actual SQL Server features supported by the deployment target.

Do not modernize or redesign legacy vSRO objects merely for style. Preserve compatibility with the actual OpenVSRO deployment and its SQL Server version. If the existing schema has inconsistent patterns, document the relevant local convention and follow the nearest equivalent feature family rather than introducing unrelated inconsistency.

## F.3 Reuse before adding

Before creating a table, column, stored procedure, or trigger:

1. Search the full database object catalog for an existing object with the same purpose.
2. Search server source for its current read/write behavior.
3. Check existing reference data, configuration records, transaction ledgers, and audit/log structures.
4. Check whether the existing object can be safely extended without breaking vSRO behavior.
5. Check whether the required state is already derivable and therefore should not be stored redundantly.
6. Record why reuse or extension is unsafe if new objects are proposed.

Do not create parallel character, inventory, item, skill, mastery, party, guild, currency, stall, job, quest, or account state when the native vSRO system already owns that state. Do not make SQL tables the primary AI gameplay engine; the GameServer performs gameplay and persists authoritative results.

Do not add triggers by default. Use the existing server-owned transaction/application pattern unless a trigger is demonstrably required by the current architecture and its side effects are understood and tested.

## F.4 Database migrations and operational safety

Every approved database change must:

- Be additive and backward-compatible where feasible.
- Use the repository's actual migration naming/versioning convention; if none exists, introduce one consistent, documented migration mechanism.
- Include precondition checks and clear failure messages.
- Be safe to run more than once where operationally appropriate.
- Use explicit transactions when safe and supported by the target SQL Server version.
- Include deterministic rollback or a documented reason rollback is unsafe.
- Include seed data only when required, using stable keys and idempotent inserts/updates.
- Preserve existing rows, keys, relationships, and data.
- Avoid long blocking locks and large table rewrites without a measured maintenance plan.
- Include indexes justified by measured query paths and expected cardinality.
- Include data backfill/validation when adding required fields to existing rows.
- Be tested against an isolated restored audit/development database before any deployment.
- Include backup/restore instructions and a deployment order for databases and server binaries.
- Never modify a production database as part of source audit or local automated tests.

Do not assume modern SQL syntax/features are supported. Derive the required SQL Server compatibility from the actual target environment and existing project scripts. If multiple deployment SQL Server versions must be supported, state and test the lowest supported version.

## F.5 Runtime/database consistency

- GameServer remains the authority for live character, world, inventory, item, currency, reward, AI, party, job, and event state.
- Do not directly edit online character rows through CPM or a feature UI to simulate a gameplay action.
- Use the actual server services and native persistence path for online operations.
- Use transactions and idempotency for operations that transfer or award items, Silk, Gold, rewards, contracts, or ownership.
- Protect concurrent operations with the same locking/concurrency conventions used by the project.
- Define crash recovery and reconciliation for multi-step operations.
- Keep caches synchronized with durable database state and document cache invalidation/refresh behavior.
- Never let stale client data overwrite newer server-owned state during reconnect.
- Avoid database work on critical world ticks; follow the existing asynchronous/background persistence model where available.

## F.6 Feature-specific examples — investigate, do not assume

The following examples explain the expected analysis depth. They are not permission to hardcode table names or presume existing implementation:

- **Native AI Characters / Offline AutoBot:** determine whether native character, inventory, skill, mastery, account, and persistence objects can safely represent AI and offline control. Identify the minimum AI profile/control/session/task/statistics data that is genuinely new. Map ownership and reconnect state to actual server lifecycle code.
- **Magic Pop Auto Play:** locate the real Magic Pop definitions, material items, reward pools, probabilities, transaction procedure/path, and attempt history. Reuse the actual reward mechanism; add only minimal durable Auto Play configuration or audit state if required.
- **Animated RGB Names:** determine whether character titles/name colors or cosmetic ownership already exist. Store only the effect selection, ownership, and expiration state that cannot be derived elsewhere. Animation frames must be client-rendered, not database writes.
- **Silk Stall:** locate the true Silk balance/ledger and original stall/item escrow flow. Reuse the existing currency and item transaction model; do not create a parallel Silk wallet.
- **Reverse Scroll Party Movement:** inspect Reverse Scroll reference definitions, party membership, teleport rules, region links, cooldown/persistence conventions. A new table may not be required if the feature is stateless apart from a cooldown already supported by existing state.
- **GM Item Actions:** trace item reference data, item allocation, inventory update, GM authorization, and result packets. The UI must use the exact server-side allocator/persistence path.
- **New events, quests, rankings, economy, territory, crafting, or world features:** inspect existing definitions, progress tables, reward delivery, transaction logs, scheduler, and world services first. Reuse the closest native pattern and record any intentional new data model.

## F.7 Feature database acceptance gate

No feature may be marked `IMPLEMENTED` or `COMPLETE` until its Database Impact Record is reviewed and one of the five conclusions in F.1 is accepted. For features with database changes, migration, rollback, data integrity, concurrency, and persistence tests must pass. For `NO_DATABASE_CHANGE`, document why all required state is transient or owned by an existing subsystem and prove no durable state is missing.

---

# G. UPDATED PROJECT EXECUTION GATES AND DELIVERABLES

## G.1 New Phase 0 — Database Backup and Cross-Layer Audit

Before designing database changes or implementing any DB-dependent feature, complete the following Phase 0 work:

1. Read the complete root `AGENT.md` and all applicable project instructions.
2. Discover all vSRO `.bak` backups, backup sets, SQL scripts, and database artifacts.
3. Verify and safely restore relevant backup sets to isolated audit databases.
4. Extract the complete schema/object inventory and available definitions.
5. Profile all tables and inspect reference/configuration/runtime data families.
6. Trace database objects to GameServer/ShardManager/data-layer source call sites.
7. Trace client requests and Media.pk2 reference-data relationships where applicable.
8. Produce the vSRO database style guide from observed schema and source conventions.
9. Produce the server/client/database dependency graph and unknowns register.
10. Create the feature-to-database impact matrix covering the entire existing catalog and the added features.

This is a real audit deliverable, not a proposal. The agent must create the reports and extraction artifacts in the repository. It must not stop after writing a plan. If required backup files or restore keys are absent, record the verified blocker precisely, complete all safe audits possible from available artifacts, and continue only on work that does not rely on unverified database assumptions.

## G.2 Per-feature implementation sequence

For every feature, follow this order:

1. Read its feature requirements and stable Feature ID.
2. Audit relevant existing server source, client source, Media.pk2 resources, protocol paths, and the database audit catalog.
3. Find existing tables/procedures and source call sites; understand their real purpose and side effects.
4. Write the Feature Database Impact Record and cross-layer dependency record.
5. Define server-authoritative behavior, ownership, transaction boundaries, packet/API contract, persistence, recovery, and permissions.
6. Implement backend gameplay/runtime behavior first.
7. Add only justified database migrations, using actual vSRO style.
8. Implement protocol and native client integration where required.
9. Add CPM management screens/operations and native in-game UI controls only for working backend operations.
10. Build, run integration/security/recovery tests on isolated development databases, and record evidence.
11. Update feature status, dependencies, source references, DB references, and known limitations.

## G.3 Expanded mandatory deliverables

In addition to every deliverable in the base AI specification and Domains 36–41, deliver:

- Complete `.bak` inventory including every discovered backup set.
- Isolated restore manifest and integrity reports.
- Full database schema and programmability extraction for each relevant vSRO database.
- Complete table/column dictionary and data profiles.
- Reference-data extraction and client Media.pk2 mapping.
- Stored-procedure/table/trigger/function dependency graph.
- GameServer/ShardManager source-to-database call-site catalog.
- Client/protocol-to-server/database feature trace catalog.
- Verified vSRO database style guide.
- Existing database transaction and persistence pattern guide.
- Feature-by-feature Database Impact Records.
- Feature-to-database impact matrix covering all catalog domains and future additions.
- Database migration, rollback, deployment, and recovery documentation.
- Unknown/encrypted/dynamic/external/legacy object register with evidence and follow-up requirements.

## G.4 Updated definition of done

The project is not considered properly audited or implementation-ready until the agent can answer, with source and database evidence:

- Which vSRO backups exist and which databases each contains.
- What every relevant database object does.
- Which GameServer component reads or writes it and through which call path.
- Which client packet/UI/resource uses the corresponding data, if any.
- Which objects are indirectly affected by triggers, procedures, jobs, or dynamic SQL.
- Which existing native objects each feature can reuse.
- Exactly what DB changes each new feature requires—or why no DB change is required.
- How every new DB object follows the actual vSRO 1.188 naming, type, key, index, procedure, transaction, and compatibility conventions.

A feature that works only because the agent guessed the schema, inserted rows directly, created a parallel data model, or ignored existing stored procedures is not acceptable.

**Final database rule: inspect first, understand the existing vSRO data model and its connection to server/client behavior, reuse native structures wherever possible, and only then design the smallest necessary database-side implementation in the same vSRO style.**

---

# H. MANDATORY PK2 / CLIENT RESOURCE FORENSIC AUDIT

This section is mandatory and has the same priority as the vSRO `.bak` database audit. The agent must inspect **all project PK2 archives, their internal files, loose client resources, resource definitions, and the code that loads or references them**. Do not begin a feature that may require client resources until the relevant resource audit and dependency record are complete.

The objective is not merely to list PK2 filenames. The agent must understand what each archive and relevant internal resource is used for, how the original client resolves it, which existing features depend on it, and whether every requested/new feature has the assets and resource definitions it needs. If a required resource is missing, the agent must identify the correct native location and format and create/add it there when implementation reaches that feature.

## H.1 Discover every PK2 archive and resource location

Search the complete repository and all project-adjacent folders that are part of the supplied OpenVSRO workspace, including source, client, backup, media, tools, build, deployment, and reference directories.

Inventory, without assuming a fixed list:

- Every `.pk2` file, regardless of filename or directory.
- Every loose client resource directory and file outside PK2 archives.
- Client resource source folders and generated resource folders.
- PK2 extraction, inspection, generation, packing, patching, and validation tools.
- Scripts, batch files, projects, and documentation related to PK2 operations.
- Existing extracted copies of Media/Data/Map or other archives.
- Resource manifests, path lists, text indexes, localization files, and build/deployment manifests.
- Archived or backup PK2 versions that may contain resources absent from the active client package.

For each archive record:

- Full path and filename.
- File size and SHA-256 hash.
- Candidate archive type/purpose, marked provisional until verified.
- Archive header/version/format information that can be safely identified.
- Whether the archive opens with an existing project tool.
- Internal file and directory counts.
- Extraction status and any errors.
- Whether it is the active client archive, a backup, a development copy, or an unknown copy.
- Which client build/deployment configuration references it, if any.

Do not assume that an archive named `Media.pk2` or `Data.pk2` has a particular internal layout. Verify the actual archive contents and their use in the current vSRO 1.188 client.

## H.2 Preserve originals and safely extract archives

- Treat original PK2 archives as read-only audit inputs.
- Never overwrite an original or production client archive during inspection.
- Create a dedicated extracted audit copy for each archive, preserving its internal directory structure and exact path spelling/casing.
- Record extraction tool name, tool version/commit, command/options, date, source archive hash, extracted file count, and errors.
- Verify that extracted paths are unique under the target filesystem's case rules; report case-only collisions rather than silently overwriting files.
- Detect duplicate internal paths, invalid names, truncated entries, unsupported compression, checksum/integrity failures, and suspiciously empty entries.
- If archives are encrypted or use a key/configuration, identify the actual project-supported mechanism from the source/tooling. Do not print secrets or embed keys in reports, prompts, logs, or generated manifests.
- Do not use an arbitrary third-party packer or rewrite archive metadata until its compatibility with the actual client format has been demonstrated.
- Retain a verified untouched copy and a rollback copy before any later repack/patch operation.

If an archive cannot be extracted, do not guess its contents. Record the exact blocker, inspect the archive reader/loader and available source/tooling, and complete all other safe resource audits.

## H.3 Understand the actual PK2 format and project tooling

Search the repository for all PK2-related utilities and implementations. Inspect source code, build files, usage documentation, scripts, and version history where available. Search for names and concepts such as `pk2_gen`, `PK2`, `Media.pk2`, `Data.pk2`, archive readers/writers, packers, extractors, patchers, and resource manifests; these are search leads, not assumed tool names.

For every discovered tool determine:

- Whether it is an extractor, browser, generator, packer, patcher, validator, or only a partial experiment.
- Which PK2 format/version and archive features it supports.
- Whether it preserves the original directory tree, path hashing/index structure, compression, encryption, timestamps, checksums, and other metadata required by the actual client.
- Whether it can safely add, replace, and remove files without corrupting unrelated entries.
- Whether its output can be opened by the original vSRO 1.188 `sro_client`.
- Whether its source/license permits use in this project.
- Whether it has automated tests or known limitations.

Prefer an existing project-native and verified PK2 workflow. If no adequate tool exists, first document the missing capability and evaluate whether a small project-owned utility is necessary. Only implement or modify a packer when the archive format and client compatibility are understood and there is a concrete feature/build need. Do not create a second competing PK2 tool without reason.

Create a repeatable command/script for audit extraction and, separately, a deterministic build/repack workflow. Audit/extract operations must never mutate the source archive.

## H.4 Build a complete resource catalog

Index every extracted resource using both path/name and file-content/type inspection. Do not classify by extension alone. Use file signatures, parsers, existing client loaders, source references, and actual runtime observations.

Classify resources into the categories actually found, which may include:

- Native UI windows, panels, controls, buttons, frames, backgrounds, side icons, tabs, tooltips, and widget states.
- UI textures, sprites, atlases, fonts, font metadata, and color/material definitions.
- Localized strings, captions, labels, descriptions, notices, dialogs, and text tables.
- Item icons, item visual definitions, item names/descriptions, and item-related effects.
- Skill icons, skill visual/effect references, skill names/descriptions, and action/effect definitions.
- Character, NPC, monster, Unique, pet/COS, equipment, weapon, armor, costume, and animation resources.
- Effects, particles, auras, hit effects, buffs, teleport effects, and other visual effects.
- Map, region, terrain, navigation, collision, object-placement, building, portal, and world resources, if present.
- Audio, music, sound effects, and associated metadata, if present.
- Client configuration, reference data, binary tables, scripts, and other formats actually discovered.
- Unknown or proprietary binary resources pending parser/loader identification.

For every resource or logical resource family, record:

- Original archive and exact internal path.
- File type/format, determined from evidence.
- File dimensions, frame count, encoding, or other applicable metadata.
- Related resource groups and dependencies (for example, a UI definition referring to a texture or string key).
- Referencing client source file/class/function or loader, where identifiable.
- Related reference-data or database identifiers, where applicable.
- Whether the resource is used by the current client, unused/legacy, duplicated, or not yet determined.
- Whether it can be reused for a requested feature.
- Whether modification is safe and what else would be affected.

Do not label an asset unused merely because a text search found no filename reference. Account for generated paths, hashed paths, indexed resource IDs, data-driven lookups, resource tables, and indirect loading.

## H.5 Trace PK2 resources into the original client source

Inspect the original `sro_client` resource-loading architecture and document the real path from resource request to rendering/use. Identify, where present:

- PK2 archive initialization and mount order.
- Archive reader, path normalization, hashing/index lookup, decompression, and file-stream code.
- Resource managers, caches, and lifetime/cleanup rules.
- UI definition/window/control loaders.
- Texture, sprite, font, animation, mesh, skeleton, effect, and sound loaders.
- Text/localization loaders and encoding rules.
- Reference-data loaders that map IDs to resource paths.
- Error/fallback behavior when a file or resource ID is missing.
- Client-side caching and whether hot reload is supported.
- Build and runtime assumptions about archive names and locations.

For each important resource family, provide evidence from source call sites and the exact relevant loader/consumer. Where source does not expose the full behavior, record the unknown and verify through a controlled runtime test; do not invent a loader contract.

Also inspect the client-side drawing/rendering code needed by the new features. Determine whether the existing renderer can support required UI controls, gradients, animated text, map markers, icons, or effects natively. Do not assume that adding an image to Media.pk2 alone makes a new feature functional; the client may also require a native window/control, a renderer change, data binding, and a protocol response.

## H.6 Cross-reference PK2 resources with vSRO database and server reference data

Connect this audit to Section E's restored `.bak` databases and the GameServer source-to-database audit.

For each relevant reference-data family, identify the actual schema/table/column/object and corresponding client resource lookup. Do not assume table names or IDs before inspecting the backup and source.

Examples of relationships to verify include:

- Item/reference IDs to item names, descriptions, icons, models, and inventory/stall visuals.
- Skill/reference IDs to skill names, descriptions, icons, requirements, and effects.
- Character/NPC/monster/Unique reference IDs to names, models, animation sets, effects, and spawn/world references.
- Region/teleport/portal IDs to map, destination, navigation, and UI map data.
- Costume/equipment IDs to visual resources and display names.
- UI string keys to localized text and the feature or packet state that displays them.

For each link, document the complete evidence chain:

`Database/reference record → GameServer or client reference-data consumer → resource ID/path/key → PK2 entry or loose asset → client loader → visible/gameplay use`

Where server source uses a reference ID but the client needs a separate media/resource mapping, record both sides and how consistency is maintained. Identify missing references, mismatched IDs, invalid paths, missing icons/models, orphaned definitions, duplicates, and resources present in PK2 but unreachable from any verified feature path.

## H.7 Feature-by-feature PK2 and client-resource impact assessment

Before implementing **any** feature or system—existing catalog domains, AI systems, new gameplay systems, GM tools, or future additions—the agent must conduct a resource impact assessment in addition to the database impact assessment in Section F.

For each stable Feature ID, answer all of the following:

1. Does the feature need any original-client UI window, control, button, icon, image, text/string, font, animation, effect, map asset, model, or other PK2 resource?
2. Does the required resource already exist in an active PK2 archive, an older/backup PK2 archive, a loose-resource directory, the source tree, or a verified reusable resource family?
3. What is the exact existing archive path/internal path and what evidence proves that it serves the required purpose?
4. Can it be reused unchanged, reused with a safe localized/configuration change, extended, or must a new resource be created?
5. If missing, what exact asset or resource definition is required, in what native format, at what internal path, and which client loader consumes it?
6. Does the feature require only a resource, or also a native `sro_client` code change, UI definition, text-table change, reference-data mapping, protocol extension, or server-side behavior?
7. Does the feature need CPM resources separately from PK2 resources? CPM is a standalone desktop application and must use its own UI assets; do not add desktop-only images to Media.pk2 unless the original game client also needs them.
8. What other features or screens share the same asset, and what regression risk would a change introduce?
9. What is the resource packaging, rollback, compatibility, and acceptance-test plan?

Use one of these explicit conclusions for every feature:

- `REUSE_EXISTING_PK2_RESOURCE` — a verified existing PK2 resource already satisfies the requirement.
- `EXTEND_EXISTING_PK2_RESOURCE` — an existing resource or resource family can be safely extended.
- `ADD_NEW_PKG2_RESOURCE` — a new native client resource is genuinely required and its format/path/loader are verified.
- `SOURCE_CODE_ONLY_NO_NEW_RESOURCE` — required behavior is implemented in source using existing UI/resources, with evidence that no new PK2 entry is needed.
- `NO_CLIENT_RESOURCE_REQUIRED` — feature is server/CPM-only or has no original-client resource requirement; explain why.
- `BLOCKED_PENDING_RESOURCE_EVIDENCE` — archive, loader, format, mapping, or required asset is unavailable/unknown.

Do not use a conclusion without evidence. A feature may have multiple resource records if different screens, locales, icons, or effects are involved.

## H.8 Required resource impact examples — investigate, do not assume

The following examples establish the level of detail required; they do not presume that any resource already exists:

- **Native AI Manager / player menu:** inspect existing native menu/window/control patterns, layouts, button states, icons, text keys, fonts, and localization. Reuse original components where possible. Add new UI assets only when the source UI framework and loader support them.
- **AI Player Browser / Party Manager / Mercenary / Taxi screens:** inspect existing character, party, COS, NPC, and companion-related icons, labels, UI patterns, map markers, and status visuals. Verify which data are delivered by the server and which visuals are only client presentation.
- **AutoBot / Offline AutoBot configuration and statistics:** determine whether existing UI controls and icon families can be reused. Statistics may require server/protocol work but not necessarily new PK2 art; record the actual result.
- **Magic Pop Auto Play and reduced animation:** inspect the original Magic Pop UI, result panel, animation/effect resources, text strings, and client timing/rendering code. Determine whether the change is source-only or requires a new resource. Do not alter reward data or probability assets to shorten presentation time.
- **Animated RGB player names:** inspect the actual name-label renderer and font/text capabilities. A source-only renderer change may be sufficient; new textures or font assets must not be assumed. If a gradient cannot be achieved by the native text renderer, record the limitation and supported alternative.
- **Silk Stall:** inspect original stall/trade windows, item slot visuals, Silk/currency icons, confirmation dialogs, and localization. Add only missing native UI resources.
- **Reverse Scroll — Move to Party Member:** inspect Reverse Scroll item UI, party member list components, teleport/location strings, and existing selection dialogs. Reuse the original list/control style where feasible.
- **Native GM UI Panel:** inspect existing GM console, native game windows, item browser, character list, search controls, icons, item previews, confirmation dialogs, and text strings. The GM panel must be built using the original client UI framework, not an overlay or ImGui.
- **New quests, achievements, seasons, events, crafting, dungeons, factions, territories, and world systems:** assess each actual window, icon, NPC/model/effect/map/region/string requirement individually. A new gameplay system does not automatically require new world art; conversely, a new dungeon or map cannot be declared complete if its required world/navigation/model resources are absent.
- **RGB, titles, auras, cosmetics, and new visual effects:** check the native rendering and effect pipeline, resource file formats, ownership/ID references, other-client visibility, and Media/Data package mapping.

## H.9 Missing-resource creation and placement rules

If the impact assessment proves a required resource is missing, the agent must not leave the feature as a placeholder or silently reference a nonexistent path.

It must:

1. State exactly what is missing and which Feature ID requires it.
2. Search all active/backup PK2 archives, loose-resource folders, source assets, and reusable native resource families one final time.
3. Identify the correct native format, internal path convention, naming/casing convention, dimensions/atlas layout, animation structure, text encoding, and resource ID/key expected by the actual client loader.
4. Identify the correct archive (or loose-resource location, if the client genuinely loads it there) from source/build evidence. Do not put every asset into Media.pk2 by assumption.
5. Create the new resource in that verified native format and location, preserving existing art/style and licensing requirements. For UI art, provide all necessary states (normal, hover, pressed, disabled, selected) only where the control framework uses them.
6. Add or update the corresponding UI definition, localization/text entry, reference-data mapping, resource registration, or client code required to make the asset reachable.
7. Update the deterministic resource manifest and PK2 packaging input list.
8. Repack only the intended archive using the verified project-compatible toolchain, without changing unrelated files.
9. Validate that the resulting archive opens, enumerates, extracts, and is read by the original client.
10. Run a clean-client test that exercises the actual feature and checks for missing-resource errors, bad paths, visual corruption, and UI regressions.

When the requested feature needs map geometry, terrain, collision, navigation, or complex 3D assets that cannot be created safely from the available source/resources, record a specific blocker and required authoring inputs. Do not fabricate a region, invalid collision map, or dummy asset and call the feature complete.

If a feature can reuse an existing native resource, do not create a near-duplicate icon, texture, window, model, or text table merely for cosmetic uniqueness. Follow the original Silkroad resource style and preserve consistency.

## H.10 Localization and text-table integrity

- Inventory all localization/text resources and determine their actual format, code page/encoding, key/index scheme, and client loading path.
- Map new menu labels, tooltips, notifications, error messages, GM action labels, and feature descriptions to the actual text-key system.
- Do not hardcode user-facing strings in client code if the original client uses resource text tables for that class of content.
- Preserve existing keys and ordering requirements; avoid duplicate IDs and accidental key shifts.
- Add translations only for languages supported by the project. For unsupported translations, provide an explicit fallback consistent with the existing client.
- Validate text encoding and display of Arabic/English or other project-supported scripts where applicable; do not assume UTF-8 if the original resource uses another encoding.
- Verify that text-table edits do not change unrelated item, skill, NPC, quest, or UI labels.

## H.11 PK2 build, packaging, and rollback requirements

For every approved PK2/resource change:

- Keep the original archive immutable and record its hash.
- Produce a deterministic list of added/replaced/removed entries.
- Record source asset path, final internal archive path, feature ID, resource type, and reason for change.
- Preserve the archive format and metadata required by the original vSRO client.
- Use a reproducible build/repack command with pinned tool version and documented prerequisites.
- Validate archive integrity and verify all expected entries exist exactly once.
- Extract the newly generated archive into a clean verification folder and compare it with the intended resource manifest.
- Confirm there are no accidental deletions, case/path collisions, duplicate IDs, missing dependencies, or unrelated content changes.
- Generate before/after hashes and a resource diff report.
- Provide a rollback package and exact restoration instructions.
- Do not deploy a modified PK2 to a live client package until the clean-client integration test passes.

The client build environment must also be verified. The user-specified DirectX SDK location is:

`E:\OpenVSRO-backups\OpenVSRO\ThirdParty\dxsdk`

Check whether this exact directory exists in the current repository/build environment and inspect the required headers, libraries, include paths, library paths, and project/CMake/build-script references. Preserve this location as the requested SDK path when it is valid. If it does not exist in the active checkout, report the discrepancy and locate the actual SDK copy; do not silently substitute another SDK or change project paths without documenting the reason. Verify the 32-bit/x86 client build configuration and all required DirectX 9-era dependencies from the actual project files.

## H.12 Required PK2 audit reports and repository artifacts

Create a dedicated audit output tree under the repository using its existing documentation/audit conventions. If no convention exists, use a clearly named directory such as `Docs/Audit/PK2/` and retain machine-readable manifests alongside readable Markdown reports.

Required deliverables:

1. `PK2_Archive_Inventory.md` — all PK2 files, location, hash, size, role evidence, and audit state.
2. `PK2_Archive_Inventory.csv` or JSON — machine-readable archive inventory.
3. `PK2_Extraction_Report.md` — tools, versions, options, extraction counts, errors, collisions, and integrity.
4. `PK2_Internal_File_Manifest.csv` or JSON — every extracted file with archive, internal path, hash, size, detected type, and metadata.
5. `PK2_Resource_Catalog.md` — categorized explanation of relevant resource families and their actual use.
6. `Client_Resource_Loading_Map.md` — original client loader/source call paths and resource resolution behavior.
7. `PK2_DB_Client_Reference_Map.md` — verified database/reference-data to client resource mapping.
8. `Feature_Resource_Impact_Matrix.csv` or JSON — one record for every stable Feature ID, including all future features.
9. `Missing_Resource_Register.md` — missing resources, required native formats/paths, blockers, and creation plan.
10. `PK2_Toolchain_and_Repack_Guide.md` — verified extraction/build/repack/validation workflow.
11. `PK2_Change_Manifest.md` — every intentional resource change and rollback mapping.
12. `Client_Asset_Regression_Test_Report.md` — clean-client test results and unresolved visual/resource issues.
13. `DXSDK_Client_Build_Environment.md` — verification of the specified SDK path, required libraries, architecture, and build integration.

The resource manifest must link each entry to its Feature ID(s), source consumer(s), database/reference IDs where relevant, and final package path. Do not produce only a sample manifest; inventory the full discovered archive contents.

## H.13 PK2 audit completion gate

The PK2 audit is not complete until:

- All discovered PK2 archives have been inventoried and their relevant contents safely extracted or have a specific documented blocker.
- All internal entries have a manifest with hashes and detected types, including unknown files.
- The original client resource-loading architecture is traced with source evidence.
- Relevant resource families are mapped to the database/reference data and actual client use.
- Every catalog Feature ID has a resource impact assessment, including a justified `NO_CLIENT_RESOURCE_REQUIRED`/`SOURCE_CODE_ONLY_NO_NEW_RESOURCE` result where appropriate.
- Every missing required asset has a verified native location, format, loader contract, and implementation plan.
- The project's PK2 build/repack toolchain is verified or a concrete tooling blocker is recorded.
- The specified DirectX SDK location and client build prerequisites are checked.
- The reports and machine-readable manifests exist in the repository.

A feature is not complete if its UI refers to a missing icon/string/window, if its client expects a nonexistent resource path, if a required model/effect/map resource is absent, or if the PK2 package has not been validated by the original client.

**Final PK2 rule: inspect every archive and loose resource, understand how the original vSRO 1.188 client loads and uses it, map existing resources to every feature, reuse what is already present, and create/package only the missing native resources at the verified locations. Never guess the archive, internal path, file format, resource ID, or loader behavior.**

---

# I. COMBINED DATABASE + PK2 + SOURCE IMPACT GATE

The `.bak` database audit in Sections E–G and the PK2/client-resource audit in Section H are two halves of one mandatory cross-layer audit. Neither is sufficient alone.

Before implementation of every feature, the Feature Impact Record must contain all of the following:

- **Server:** source modules, runtime services, ownership/thread rules, handlers, and authoritative gameplay path.
- **Database:** relevant restored database, objects, reference/configuration rows, transaction path, and the accepted Database Impact conclusion from Section F.
- **Client source:** native UI/rendering/resource loader, relevant classes/functions, and required code changes.
- **PK2/resource:** archive, internal paths, strings, icons, models/effects/maps, reuse/missing-resource conclusion from Section H.
- **Protocol:** request/response payloads, serialization/parsing, compatibility/version handling, and validation.
- **CPM:** standalone desktop screens and real management API operations, if applicable.
- **In-game UI:** player/GM windows and resource dependencies, if applicable.
- **Tests:** server gameplay, SQL integrity, client rendering, archive integrity, restart/reconnect, and regression tests as applicable.

A feature cannot enter implementation merely because the server logic appears straightforward. It must first have enough evidence to determine whether the feature needs database changes, PK2 resources, client source changes, protocol changes, or no change in one or more layers.

Maintain a single cross-layer matrix with these columns at minimum:

`FeatureID | FeatureName | ServerSources | DatabaseObjects | DBImpactConclusion | ClientSources | ProtocolChanges | PK2Archive | PK2InternalPaths | ResourceConclusion | CPMModule | InGameUIModule | Dependencies | Status | Evidence | AcceptanceTests`

For future features, add the Feature ID and impact record before coding. Do not allow new feature work to bypass the same audit process.

## I.1 Final implementation priority remains unchanged

1. Complete source, `.bak` database, and PK2/resource forensic discovery in parallel where possible.
2. Implement and prove Native AI Character Runtime.
3. Implement and prove combat, navigation, movement, progression, inventory, loot, and persistence.
4. Implement and prove real-player Offline AutoBot and safe control handover/recovery.
5. Implement AI parties, companions, mercenaries, taxi, economy, job, social, quest, and world gameplay.
6. Implement the remaining gameplay feature catalog, including Magic Pop, RGB names, Silk Stall, Reverse Scroll party movement, and working GM actions.
7. Implement CPM screens for verified working backend features.
8. Implement original `sro_client` player/GM UI and package only the required, verified native PK2 resources.
9. Run full server/database/client/CPM integration, packaging, recovery, and regression tests.

The audit is a prerequisite for safe implementation, not a reason to stop at documentation. After each audit gate is satisfied, continue with the highest-priority implementable backend work and record blockers precisely.

---

# PART 3 — PUBLICLY DOCUMENTED vSRO PAID-FILTER RESEARCH & FEATURE CATALOG

**Research snapshot:** 26 December 2026  
**Target project:** OpenVSRO / Silkroad Online vSRO 1.188  
**Purpose:** Competitive feature research and additive requirements for the existing Master Agent Specification.  
**Important:** This section documents publicly advertised or publicly described products. It is not proof that a product works, that every feature is included in every license, or that a feature is compatible with the current OpenVSRO checkout. The Agent must verify implementation requirements against the actual source, `.bak` databases, client, protocol and PK2 resources before building anything.

## 3.1 Research methodology, evidence labels and scope

Search and review the public vendor documentation, public feature pages, public sales/listing pages and community release threads available at the time of this research. Feature claims are preserved as vendor/community claims, not converted into verified technical facts.

Use these evidence labels throughout this section:

- **OFFICIAL_VENDOR_DOCS** — a vendor's own product feature page, guide or documentation.
- **VENDOR_SALES_LISTING** — a public product listing/sales post attributed to the vendor or seller.
- **HISTORICAL_COMMERCIAL** — a product publicly advertised as paid/rented in an earlier period; current availability or support is not established.
- **COMMUNITY_RELEASE** — a community release or feature summary; not proof of a paid product.
- **UNVERIFIED_LEAD** — product name or sales claim found, but no sufficiently detailed public feature catalogue was accessible.
- **NOT_A_FILTER / ADJACENT_TOOL** — useful adjacent tooling, but it must not be represented as a packet filter.

### Product identity rules

1. `vSroMax Filter` (a product advertised for vSRO 1.188 as a monthly rental in 2026) and `VSROMAX V2 / V4.x` (an older custom server/client package with a separately advertised monthly Premium version) are different products. Never merge their features, code, database patches or compatibility claims.
2. `WFilter` was advertised with a Premium edition in an older product thread, but a later 2026 release post says its full source was released for free. It is therefore a historical paid reference, not a currently verified paid-only product.
3. `NaviFilter` has historical Premium feature claims, but a 2026 public thread is explicitly a cracked/leaked release and says the original developer is unknown. Do not treat the cracked package as a legitimate current commercial product or as a safe implementation reference.
4. `Z-Filter` and `STFilter` are useful community/free references, but they are not included in the verified current paid-product list.
5. `TGuard` has a recent vSRO commercial/security advertisement, but the accessible public post does not expose a detailed feature-by-feature specification. Do not invent its feature set.
6. A search for `VanguardR` did not establish a verifiable vSRO 1.188 filter product or public vSRO feature catalogue. Public references that use `Vanguard-R` point to the iSRO-R ecosystem. Do not merge iSRO-R/Vanguard-R features into vSRO scope without new direct evidence.
7. `F8Filter` was publicly advertised as a paid vSRO filter in 2020. Later community remarks suggest the service may have become inactive or its vendor stopped publishing; current availability must be confirmed independently.
8. The catalog below is the set of products for which public materials could be located during this research. It is not a guarantee that no private, invite-only or unindexed paid filters exist.

## 3.2 Main products with detailed public feature information

### 3.2.1 VSROPlus — official feature catalogue

**Evidence:** OFFICIAL_VENDOR_DOCS.  
**Public reference:** [VSROPlus Features](https://vsroplus.com/features), [VSROPlus Help Center](https://vsroplus.com/helpcenter/features).  
**Advertised coverage:** protection, connection security, client UI, gameplay configuration, job, uniques, guild/union, alchemy, item restrictions, events, live commands and operational visibility.

#### A. Network protection and server edge

- DDoS protection for exposed service infrastructure.
- Exploit protection against known exploits and claimed detection/blocking of new exploit patterns.
- Spam and flood protection across its modules.
- Automated blocking of offending IP addresses.
- Guard/front-door infrastructure so public players connect through VSROPlus guards rather than directly reaching the protected original services.
- Discord and email support are included as service/support claims, not gameplay features.
- Error/exception logs for errors raised by database-backed systems.

#### B. Player account protection and connection controls

- Hardware ID / PC connection limit.
- IP connection limit.
- SOCKS 4/5 proxy detection/blocking claim.
- IP exceptions/custom limits for internet cafés or shared networks.
- Permanent IP block.
- Secure GM IP allowlist.
- Secure GM PC/HWID allowlist.
- Permanent PC/HWID block.
- Per-PC custom limit.
- Opcode/packet blacklist.
- Per-opcode cooldown to reduce repeated or abusive packet use.
- Character secondary PIN/account lock.
- Prompt for PIN when an account is accessed from a different PC.
- Lock account items, Silk and other protected content against unauthorized access.

#### C. Client menu, visual identity and player UI

- Special Reverse/Return Scroll functions: move to a party member and move to saved locations.
- In-game event schedule/countdown window.
- AFK bubble over idle characters after a configurable period.
- Custom character icons.
- Customizable main Game Menu.
- Additional shortcut icons; product page states icons can be added for server content.
- Colored Global messages, including colored display above the character.
- Custom notifications to a player or all players, supporting different chat/notification channels and configurable colors.
- Static or character-specific colored titles.
- Live character-name color changes through scroll or GM command without teleport.
- Player-created custom titles with Silk pricing and color options.
- Custom event counters for leading players/guilds.
- Custom job counters with job kills and job-type totals.
- Custom chat colors for all supported chat types.
- Permanent buffs, including built-in/default skills and configurable additional skills.
- Hide character/object names in selected worlds or regions.
- Custom social shortcut icons/links.
- Dynamic rankings that can be configured with additional ranking types.
- Title storage/library so purchased titles can be selected again.
- Points UI for custom point types with daily and weekly limits (examples: unique, job and honor points).
- Item Chest for online item delivery without needing free inventory slots at delivery time.
- Custom actions on an Action window, backed by configured stored procedures.
- Colored guild names, including event/Fortress winners or paid cosmetic options.
- Equipment comparison UI.
- Built-in player/Grab Pet pickup filter for non-bot or controlled-bot servers.
- Chat item links in all supported chat types, activated through a client modifier + item click.
- Wider item tooltip.
- Improved shop price formatting with separators and colors.
- Configurable default name colors for normal, party, murder, enemy and pet states.
- Auto Equipment; can be user-triggered or triggered on teleport/login.
- Game Assistants with limited console permissions (example: notice-only support role).
- Stall Network for browsing open stalls without walking to each stall.

#### D. General configuration and server/client patches

- Zoom patch/zoom capability switch.
- Editable automated notification texts and translations.
- Abuse/bad-word filter for chat and public text.
- Silk-per-hour rewards, interval and amount settings, with per-PC/client earning limits and character selection.
- Max-level/client patching for character cap, pet cap, party formation and related level values.
- Disable Green Book option.
- Chinese-only server mode, including routing character creation to Chinese and additional server-side checks against European character creation through bots.
- Higher Stall Gold limit advertised up to 500B.
- Old underbar UI patch.
- Discord Rich Presence / Discord bot notification integration.

#### E. Job system controls

- Job PC/HWID limits.
- Configurable maximum Job level.
- Configurable job-leave penalty.
- Anti-abuse rule preventing Thieves from using Return inside/near towns.
- Anti-abuse rule preventing Traders from dropping trade goods inside/near towns.
- Show Guild name while a character wears a Job suit.
- Separate Berserker cooldown under Job mode.
- Disable Exchange under Job mode.
- Disable Stall under Job mode.
- Disable Trace under Job mode.
- Disable Skill/Mastery upgrades while Jobbing.
- Per-job role restrictions are described in the product page; verify the exact available switches with the vendor documentation before assuming further behavior.

#### F. Uniques, guilds, unions and Fortress War

- Block or restrict STR characters from attacking INT uniques, and vice versa.
- Per-unique custom spawn/appearance message.
- Per-unique custom death message.
- Unique History UI: alive uniques, previous kills and killer names.
- Unique Target Effect on the character targeted by a Unique.
- Top-eight Unique damage counter.
- Unique spawn/death stored-procedure triggers.
- Guild/Union leave penalties.
- Guild member caps configurable per Guild level.
- Fortress War heart damage counter showing the leading Guilds.
- The broader feature page also describes Guild/Union controls and Fortress-related counters; exact scope must be checked against product version.

#### G. Alchemy controls

- Plus-upgrade announcement at a configured threshold.
- Configurable alchemy fuse duration/time.
- Disable creation of Advanced Elixirs when destroying items.
- Disable Element production from item destruction.
- Disable Stone production from item destruction.
- Configure Astral recovery level after failure.
- Configure Astral effect threshold/level.
- Maximum Plus for player equipment.
- Maximum Plus for Devil/Angel spirit equipment.
- Block fuse attempts at selected plus levels when the item has no Immortal.
- Disable use of Advanced Elixirs on player items.

#### H. Item, movement and region restrictions

- Stored-procedure trigger on Reverse/Return Scroll use, including the selected Reverse type.
- Trigger on FGW Pillar use for custom cooldown, PC limit or usage-type rules.
- Custom unbreakable item cooldowns.
- Job-only cooldowns separate from normal-mode cooldowns.
- Cooldown groups linking two or more items.
- Persistent/lifetime cooldowns that survive relog.
- Restrict items to Job mode or forbid them in Job mode.
- Combat-state item restrictions.
- Safe-zone and non-safe-zone restrictions.
- PC-shared item cooldowns across multiple characters.
- Prevent item dropping in configured areas.
- Prevent Gold dropping in configured areas.
- Force PvP state/cape behavior in configured regions.
- Disconnect AFK characters in configured events.
- Configurable revive delay.
- Configurable PvP cape equip delay after entering a region.
- Hide names in specified regions/events.
- Per-region PC/HWID limits.
- Force camera state in configured regions.
- Configure resurrection type by region (town return or revive in place).

#### I. Quest, Academy, instant delivery and action performer

- Quest delivery trigger for custom delivery rewards.
- Daily quest PC/HWID limit.
- Instant/live Buff delivery.
- Instant Weather/Climate change.
- Instant EXP grant.
- Instant Gold grant.
- Timed HP decrease/damage action.
- Live Title change.
- Live Item delivery.
- Live forced PvP cap.
- Live SP grant.
- GM/action performer: self teleport, return to town, disconnect (with/without message), warp a character to coordinates, spawn monster at selected coordinates and send event timers/warnings.
- Academy create/establishment enable/disable.
- Academy establishment level and Gold fee.
- Academy invite enable/disable.
- Academy invite minimum/maximum levels.
- Academy Guardian Assistant maximum count.

#### J. Logging, live state and event systems

- Globals logger/stored-procedure hook.
- Login logs.
- Character selection trigger.
- Live Players table.
- Live Parties table with party master/member information.
- Global chat mute/punishment intervals.
- Party Monster spawn-rate / required party-member count settings.
- Berserk cooldown and separate Job Berserk cooldown.
- CTF reward customization (kill/win/lose/draw outcomes).
- Battle Arena reward customization (win/lose/draw outcomes).
- Custom Event Register UI.
- Timed Unique spawning at fixed or random locations.
- Timed notifications.
- Linked Schedules: serial command sequences at configured times, including unique spawn, notice and event start.
- Trivia.
- Lucky Party Number.
- Kill the GM.
- Hide & Seek.
- Search & Destroy using spawned monster/Unique objectives.
- Alchemy challenge event.
- Last Man Standing.
- Survival Arena / Free For All with live top-player/self-rank counters.
- Random PvP matching / 1v1 challenge with daily entry limits and rewards.
- Yellow countdown timer for events.
- CTF and BA result triggers.
- CTF/BA flag-pick anti-cheat.

#### K. Customer/live management operations

- Live give Item, Gold and Silk.
- Live teleport/revive player.
- Spawn/remove monster.
- Live title and name-color change.
- Online-player/activity/log viewing from the customer panel, including remote/mobile access claims.
- Protected public ingress/guard infrastructure.

**Sources:** [VSROPlus official feature page](https://vsroplus.com/features); [VSROPlus Help Center feature index](https://vsroplus.com/helpcenter/features).

### 3.2.2 MaxiGuard — official feature catalogue and developer system

**Evidence:** OFFICIAL_VENDOR_DOCS.  
**Public references:** [MaxiGuard Showcase and Developer Handbook](https://www.maxiguard.org/docs-site/?lang=en), [All Features](https://www.maxiguard.org/docs-site/index.php?lang=en&page=features), [Architecture](https://www.maxiguard.org/docs-site/index.php?lang=en&page=handbook%2Farchitecture), [SQL Integration Basics](https://www.maxiguard.org/docs-site/index.php?lang=en&page=handbook%2Fsql-basics), [Editable Triggers](https://www.maxiguard.org/docs-site/index.php?page=triggers%2Foverview).

The vendor advertises **62 named features, 300+ panel settings, 35+ dedicated setting pages and 60+ SQL triggers**. These are vendor-stated counts and should be rechecked against the live docs when the Agent performs its own research.

#### A. Events & PvP — nine feature entries

1. Capture the Flag (CTF): configurable eligibility/level limits, custom rewards and live match timer.
2. Battle Arena: per-mode rewards, AFK removal and minimum level.
3. Fortress War tools: kill counter, heart DPS, tax limits, hidden names and fair-play controls.
4. Event Register: in-game event browsing and one-click registration.
5. Event Schedule: weekly event schedule and optional compact/mini schedule.
6. Event Zones: turn regions into Solo, Team, Party, Guild or Union event areas.
7. PvP areas & event privacy: hide names, titles, Guilds and visual effects; equalize character appearance in event areas.
8. Kill Counter & Event Timers: live event scoreboards and region/global countdown timers.
9. Magic POP Control: configure Magic POP prizes and allow faster player rounds.

#### B. Interface — fourteen feature entries

1. Title Manager & custom titles, including title/color selection and optional sale of title changes.
2. Icon Manager: unlockable character-name icons, managed from SQL.
3. Achievements: progress-based objectives and rewards driven by SQL.
4. Attendance Calendar: daily check-in calendar with rewards.
5. Character Chest: deliver items to online or offline players into an in-game chest window.
6. In-game Browser: display server web pages such as shop, ranking, videos and guides inside the client.
7. Main Menu & extra icons: branded menu with shortcut buttons.
8. Custom Charts: player/server-data windows populated from SQL queries.
9. Second quick-slot bar with independent hotkeys.
10. Combat HUD extras: monster HP percentage, Unique target, AFK bubbles, item comparison and related HUD additions.
11. Oldschool mode: classic EXP bar, login screen, alchemy, tooltip, sidebar and cape appearance options.
12. Changelog window shown after login.
13. Grant Name window for Guild members.
14. Account lock & PIN code: secondary password for character/account protection.

#### C. Rankings & Stats — four feature entries

1. Dynamic Ranking: in-game window with Unique, Job, Honor and five custom ranking tabs.
2. Unique History: records which player killed which Unique, when and where, with damage details.
3. DPS Meter: damage rankings for Uniques, Parties and Fortress heart.
4. Unique notices & points: custom spawn/kill notices and per-Unique point values.

#### D. Quality of Life — six feature entries

1. Improved Auto Potion for player character and pets.
2. Pick Filter: choose the exact item categories/types collected by Grab Pet.
3. Inventory & Storage Auto Sort: sort/stack inventory, storage and pet inventory.
4. Auto Stat & Auto Skill: auto allocation of stat points/masteries/skills on level-up or from skill interface, according to settings.
5. Live Switchers: model, glow, gender and item-refresh switches without relog.
6. Client options: unlimited zoom, client title, English text and chat restrictions/options.

#### E. Gameplay Rules — fourteen feature entries

1. Level, Mastery & Server Caps: level/mastery limits, character slots and related caps.
2. Unique Fight Rules: level difference, STR/INT, race and Job restrictions for Unique fights.
3. Job System Rules: more than twenty switches for Trader/Thief/Hunter behavior and Job penalties.
4. Region & Item Restrictions: region-specific rules for skills, items, pets, parties and teleports.
5. Cooldowns: chat, exchange, stall, teleport, reverse, pet and related cooldowns.
6. Combat & Battlefield Rules: block exit, teleport, stall and exchange during combat/battlefields.
7. Target Support Rules: cooldown and Party/Guild/Union usage rules for Target Support.
8. Reverse & Resurrection: special Reverse Scroll behavior, per-region reverse/resurrection limits and resurrection policy.
9. Party & Party Matching: party matching size, party monsters and map visibility of party members.
10. Guild & Union Limits: Guild member caps by Guild level, Union size, Guild Point rules and Guild Storage restrictions.
11. Academy: graduation level, automatic academy behavior or disabling Academy.
12. NPC & Monster Settings: assign extra NPC functions; make monsters take one damage or act like structures where configured.
13. Weather Control: persistent rain/snow and intensity controls.
14. Pet Rules: pet starvation, spawning pets during combat, Fellow Pet fixes and related pet behavior.

#### F. Items & Economy — six feature entries

1. Alchemy Control: Plus limits, instant fuse, Astral fallback and material rules.
2. Plus Notices: server-wide high-Plus announcements with clickable item link.
3. Stall & Exchange: higher Gold limits, Stall Network and stalls in Job mode.
4. Silk per Hour: automatic online-time reward.
5. Item & Server File Limits: remove Blue limits, disable durability loss, NPC Plus limit and other supported constraints.
6. Trade Protection: player verification/CAPTCHA before sensitive trade actions, with SQL result hook.

#### G. Chat & Community — four feature entries

1. Global Chat: colored globals, item links, clickable URLs and level requirements.
2. Chat Colours & Messages: recolor chat channels and rewrite displayed system messages.
3. Abuse Filter: block configured words in chat.
4. Discord Integration: Discord Rich Presence and community links.

#### H. Server Tools — five feature entries

1. Conditionals: If/Then-style rule engine for server configuration, editable live.
2. SQL Triggers & Commands: 60+ SQL triggers and two command queues.
3. Login & Server List: server name, capacity display, image-code handling and beta logins.
4. GM Tools: automatic GM invisibility, inspection mode, GM exemptions and console limits.
5. IP & Connection Limits: IP and PC/HWID limits, Internet café exceptions, region limits and blocked IPs.

#### I. Documented MaxiGuard architecture and operational capabilities

The vendor documents four integrated components sharing a configuration model:

- Client addon: new UI windows, HUD, rankings, title manager, event registration, Auto Potion, Auto Sort and client visuals.
- GameServer addon: server-side rules such as caps, Guild limits, alchemy, event rewards and live GameServer actions.
- ShardManager addon: shard-wide rules such as character slots per account.
- Filter: sits in front of Gateway, Agent and Download; handles events, notices, global chat, cooldowns, region rules, Bridge commands and SQL triggers.
- Web panel: connection settings, SQL configuration, all feature configuration, trigger control, server management and settings import/export.
- Settings have different activation timing: immediately, after teleport/login, after client restart or after GameServer/ShardManager/Filter restart. The implementation must model these effect scopes explicitly.
- SQL side described by MaxiGuard includes `MaxiGuard_User` and optional `MaxiGuard_Helper` databases.
- Bridge command queue: `_BridgeCommands`, processed by Filter; typical operations include notices, windows, timers, titles and live client switches.
- GameServer command queue: `_GameServerCommands`, consumed inside GameServer; examples include warp, spawn, item and character actions.
- Both queues have planned/scheduled variants in the vendor architecture.
- Configuration/reference tables include `_Ref*` families and trigger procedures ending with `_EDIT`.
- Request triggers may accept/reject a gameplay action; completion triggers report a result after it has happened.
- The vendor warns that slow trigger procedures can delay the action that invoked them. New OpenVSRO implementations must not copy this synchronous blocking risk into a world tick.

#### J. Publicly listed MaxiGuard editable trigger families

The official trigger index exposes procedures for these gameplay events and validation points (procedure spelling is preserved from the vendor index):

- Character body-state change: `_OnCharacterBodyStateChanged_EDIT`.
- Detailed mob kill and standard mob kill: `_HandleMobKilled_V6`, `_HandleMobKilled`.
- ShardManager startup: `_OnShardManagerStartup_EDIT`.
- Item Mall purchase validation/completion: `_OnItemMallPurchaseV2_EDIT`, `_OnItemMallPurchase_EDIT`.
- NPC buy/sell request and completion: `_OnNPCBuyRequest_EDIT`, `_OnNPCBuyComplete_EDIT`, `_OnNPCSellRequest_EDIT`, `_OnNPCSellComplete_EDIT`.
- AFK detection: `_OnUserAFKDetected_EDIT`.
- Failed/successful alchemy: `_OnAlchemyFailed_EDIT`, `_OnAlchemySuccess_EDIT`.
- Live character data: `_OnCharLiveData_EDIT`.
- Stall lifecycle: `_OnStallCreated_EDIT`, `_OnStallModified_EDIT`, `_OnStallClosed_EDIT`.
- Custom CAPTCHA/verification: `_OnCustomCaptchaResult_EDIT`.
- Silk/hour payout: `_OnSilkPerHourSending_EDIT`.
- Login request validation: `_OnUserLoginRequest`.
- Trade goods buy/sell request/completion: `_OnTradeGoodsBuyingRequest_EDIT`, `_OnTradeGoodsBuyingComplete_EDIT`, `_OnTradeGoodsSellingRequest_EDIT`, `_OnTradeGoodsSellingComplete_EDIT`, `_TradeGoodsBuying_EDIT`, `_TradeGoodsSelling_EDIT`.
- Skill scroll use: `_OnSkillScrollUsed_EDIT`.
- Loading screen and GameServer startup: `_OnLoadingScreen_EDIT`, `_OnGameServerStartup_EDIT`.
- Extra button and custom actions: `_OnExtraButtonClick_EDIT`, `_OnCustomAction_EDIT`.
- Fortress registration change: `_OnFortressWarRegisterCancel_EDIT`.
- Live gender/model refresh: `_HandleGenderRefresh`.
- Unique spawn/kill: `_OnUniqueSpawnedGS_EDIT`, `_UniqueSpawned_EDIT`, `_UniqueKilled_EDIT`.
- Event register/cancel and CTF/BA rewards: `_OnEventCancel_EDIT`, `_OnEventRegister_EDIT`, `_CaptureTheFlagCustomReward_EDIT`, `_BattleArenaCustomReward_EDIT`, `_OnCaptureTheFlagRegister_EDIT`, `_OnBattleArenaRegister_EDIT`.
- Party create/join/leave and matching: `_OnPartyMatchingCreated_EDIT`, `_OnPartyLeft_EDIT`, `_OnPartyJoined_EDIT`, `_OnIncomingPartyMatchingRequest_EDIT`.
- Global message and chat command: `_OnGlobalMessage_EDIT`, `_OnChatCommand_EDIT`.
- Dungeon entry stone: `_OnDungeonEntryStone_EDIT`.
- Custom title creation: `_OnCustomTitleCreated_EDIT`.
- Character kill log: `_OnCharKillLog_EDIT`.
- DPS meter data: `_OnDPSMeterData_EDIT`.
- Quest acceptance: `_OnQuestReceive_EDIT`.
- Character get-up/revive: `_OnCharacterGetUp_EDIT`.
- Reverse Return Scroll: `_OnReverseReturnScroll_EDIT`.
- Job EXP and Job suit lifecycle: `_JobExpEarned_EDIT`, `_JobJoin_EDIT`, `_JobLeave_EDIT`, `_JobSuitRemove_EDIT`, `_JobSuitEquip_EDIT`.
- Teleport control: `_TeleportControl_EDIT`.
- Live region change: `_OnCharacterLiveRegionChange_EDIT`.
- Skill down/up request: `_OnSkillDownRequest_EDIT`, `_OnSkillUpRequest_EDIT`.
- Daily attendance request: `_OnAttendanceDailyStampRequest_EDIT`.

This list is the public index result reviewed on the research date; the vendor claims 60+ triggers and may add or rename procedures. Do not assume this enumerated list is permanently exhaustive.

**Sources:** [MaxiGuard 62 Features](https://www.maxiguard.org/docs-site/index.php?lang=en&page=features), [MaxiGuard feature showcase](https://www.maxiguard.org/docs-site/?lang=en), [Architecture](https://www.maxiguard.org/docs-site/index.php?lang=en&page=handbook%2Farchitecture), [SQL integration basics](https://www.maxiguard.org/docs-site/index.php?lang=en&page=handbook%2Fsql-basics), [Bridge vs GameServer queues](https://www.maxiguard.org/docs-site/index.php?page=concepts%2Fbridge-vs-gs), [Editable trigger index](https://www.maxiguard.org/docs-site/index.php?page=triggers%2Foverview), [Other Settings: Features](https://www.maxiguard.org/docs-site/index.php?lang=en&page=panel%2Fother%2Ffeatures).

### 3.2.3 KGuardEDGE — official product guide

**Evidence:** OFFICIAL_VENDOR_DOCS.  
**Public reference:** [KGuardEDGE English Guide](https://guide.kguardedge.com/english), [KGuardEDGE Turkish Guide](https://guide.kguardedge.com/turkish).  
**Advertised model:** first 50 player capacity free, capacity can be expanded by purchased packages; the vendor promotes a live control interface and authorized-editor roles. Current commercial terms must be reconfirmed.

#### A. Daily reward and event calendar

- Dynamic/best-event schedule that selects and highlights the next upcoming event.
- Event detail presentation, including prize and registration type.
- Daily reward eligibility/award conditions controlled by stored procedures.
- Item Chest for reward delivery.
- Custom messages in two major languages (vendor guide specifies Turkish and English).
- In-game interfaces designed to align with the client skin and native UI behavior.

#### B. Rankings

- Six configurable instant ranking options.
- Ranking UI designed as functional windows rather than only a classical menu.
- Configurable connection/shortcut buttons.
- Media.pk2 customization of ranking interface appearance.

#### C. TitleCustom inventories and cosmetics

- Icon inventory.
- Tag inventory.
- Title-color inventory.
- Hwan inventory.
- Hwan-color inventory.
- Temporary-duration versions/entitlements for these visual unlocks.
- SQL/table-based management workflow claimed by the vendor.

#### D. Custom Live DPS

- DPS display for different object types, not only Unique monsters.
- Minimum number of attackers before the DPS UI appears.
- Maximum target/object HP threshold for showing DPS.
- UI dynamically sizes according to attacker count.
- Data reportedly taken from game memory and sorted with priority for Party status.

#### E. Smart Control Interface / licensing and operations

- Live server connection status.
- Player capacity/usage information.
- Authorized editor team management.
- One-click Maintenance mode.
- Multi-game management under one user.
- Multiple users/editors for one game without sharing the primary account password.
- Adjustable player capacity packages; first 50 slots are advertised free.
- Live package capacity extension without server restart claim.

#### F. Full Skill Fixer / skill-timing integrity

- Prevents skills from being used before their defined animation time has elapsed.
- Vendor explicitly claims it does not add an extra delay between skills; it enforces the existing action/animation completion time.
- Editable by reference skill Action data (the guide specifically points to `_RefSkill.Action`).
- Presented as a fix for Imbue-related skill timing/exploit behavior.

#### G. Region and World Group System

- Create independently configurable groups of regions/worlds.
- Treat each group as a distinct rule area.
- Allow multiple events to run simultaneously with score counters bound to different groups.
- If no region list is specified, apply a group to the whole selected world.
- Detect/warn about cross-group configuration conflicts.
- Per-group IP and PC/HWID limits.
- Per-group AFK prohibition/control.
- Per-group Berserk, pet, Trace, Return, Reverse, Exchange, Resurrection, Job Change, Party and Dress/Equipment change restrictions.
- Per-group Score Counter UI with up to four columns/four rankings.
- Automatic Yellow Cape assignment and Cape-change prohibition.
- Up to 200 invisible Cape assignments for grouping/hidden-team identification (vendor claim).
- Suit/attack group types: Player, Race, Party, Guild, Union and Cape.
- Hide character names and/or Guild names.
- Skill and Item blacklists/whitelists.

#### H. Active Suit System and ScoreCounter

- Area-entry activation even when a player simply walks into the configured area.
- Makes enemy suits attackable without relying on cape or PK-stat state.
- Configurable Player, Race, Party, Guild, Union or Cape grouping.
- Multiple simultaneous ranking tabs/counters.
- Movable/relocatable counter UI designed for smaller resolutions.

#### I. Detailed Job Limitations

- Prevent a single IP/PC from being both Thief and Trader/Hunter under configured rules.
- Block SkillUp, Berserk, Grab Pet, Attack Pet, Trace, Return, Reverse, Exchange and Resurrection individually.
- Sequential teleport delay between regional transition teleports.
- Different instant-return restrictions for Trader, Thief and Hunter.
- PhBot barrier/anti-bot detection claim.
- Prevent NPC Thief/Hunter caravan spawns.
- Show Guild identity during Job mode.
- Separate restrictions for normal and safe caravan modes, including skill restrictions.

#### J. Other account/server/GM controls

- Required/authorized GM IP allowlist.
- Automatically make GM characters visible.
- Block GM local chat.
- Login IP and PC/HWID limits.
- Premium-player login priority when server is full.
- Guild and Union caps.
- Union chat size/limit control.
- Option to disable automatic Guild Point contribution from mob skill-point gains to reduce database work.
- Separate item Plus and Devil Plus caps and separate notices.
- Mastery cap and maximum character level settings.
- Zoom patch.
- PK level and PK item-drop level settings.
- Party monster spawn settings.
- Gold cap.
- Giant Mob cancellation/control.
- Toggle fixes for Blue Zerk Tube, Job disconnect, Fellow Pet speed, Avatar Blue, Teleport Snow and Exchange Gold bugs.
- Cooldown settings.
- Discord Rich Presence.

#### K. Character management / bans / activity investigation

- Detailed character-management interface.
- Inspect/manage bans.
- Inspect/manage locked items.
- Character stat information.
- Known IP addresses and known HWID addresses.
- Show other character identities that have logged in from a known IP/HWID.
- Input/output and disconnect logs with reasons for character exit/DC.

#### L. Developer integration and procedure support

- Colored Global messages with random-color picker.
- Hwan, Tag and Icon color/system management.
- Guard Commands GUI with button-to-send actions.
- Pre-teleport Stored Procedure Query; allow procedure to deny teleport and return a bilingual reason.
- Live Party procedures.
- Chat log procedures.
- KillLog procedures with detailed queryable records.
- Login/logout procedures.
- PK status procedures.
- Teleport procedures/logging; vendor describes a limbo/state queue until procedure result is known.
- Job procedures for EXP and Gold gains.
- Unique procedures with UniqueID.
- Item Chest/offline item delivery via server/database procedure path.

**Sources:** [KGuardEDGE English Guide](https://guide.kguardedge.com/english), [KGuardEDGE Turkish Guide](https://guide.kguardedge.com/turkish).

### 3.2.4 vSroMax Filter — 2026 vSRO 1.188 monthly-rental listing

**Evidence:** VENDOR_SALES_LISTING.  
**Public reference:** [vSroMax Filter — SroWay listing](https://sroway.com/threads/vsromax-filter-protection-management-events-and-custom-systems-vsro-1-188.1334/), [mirror/listing](https://www.elitepvpers.com/forum/amp.php?t=5376113).  
**Advertised scope:** vSRO 1.188 only, monthly rental, manager, self-installation or vendor installation and support during active rental.

#### A. Network and server protection

- GatewayServer, DownloadServer and AgentServer public-listener protection.
- Player traffic redirected through protected public listeners rather than direct exposure of original service addresses.
- Proxy/redirection configuration updates the service addresses sent to the client.
- Packet validation for malformed, unexpected or disallowed traffic.
- Opcode blocking and per-opcode limits.
- Exploit-pattern protection.
- Per-connection packet/byte-per-second controls.
- Per-IP connection-rate control.
- Simultaneous connection limits per IP and per listener capacity.
- Temporary runtime IP bans.
- Optional Windows Firewall integration for confirmed abusive traffic.
- IP whitelist for trusted operations.
- Multi-Filter deployment support.

#### B. HWID/IP and activity policy

- Global HWID/PC and IP limits.
- World-specific HWID/PC limits.
- Region-specific limits.
- Character-level bypass/exception.
- Trusted IP/HWID entries for Admin/test/shared-network scenarios.
- Shared-network/café/family exceptions.
- Bot/plugin restrictions in protected Job, event or Fortress activities.

#### C. Central Manager and live configuration

- Primary and secondary configuration pages.
- Network/proxy listener and redirection settings.
- Database configuration editors for items, rewards, worlds, restrictions and records.
- Event availability, rules, time, region, registration and rewards.
- World/region-specific settings.
- Central gameplay restriction pages for items, skills, Guilds, Parties, Jobs and PvP.
- Client feature controls and compatibility options.
- Live runtime switches for supported systems.
- Activity records/logs.

#### D. Gameplay limits and restrictions

- Character level and mastery limits.
- Inventory, Storage and pet capacity limits.
- World-entry restrictions.
- Teleport gate restrictions, globally or conditionally.
- Return, resurrection and transport rules.
- Move-to-party restrictions by world.
- World/region rule sets for events, dungeons and special zones.
- Hide names in selected competitive areas.
- Remove configured buffs when entering selected worlds.
- Restrict attacks on configured monsters based on player/world/activity conditions.
- Action delay/cooldown restrictions.
- Fellow Pet access/behavior restrictions.
- Configure worlds with continuous/infinite Berserk behavior.

#### E. Item, Skill and Alchemy controls

- Global skill/item restrictions.
- World-specific skill/item restrictions.
- Conditional use rules based on player state, equipment or activity.
- Custom Elixir rates per item group/Plus level.
- Custom Powder rates, independent of ordinary Elixir rates.
- Grant configured Magic Options to eligible custom/granted items.
- Item Chest reward and quantity configuration.
- Equipment and Job-suit wear/remove/use rules.
- Old-school/classic Alchemy mode.
- Static Alchemy tooltip information.
- Auto Alchemy repeated attempts with configured limits and stop conditions.
- Auto State Stone processing.
- Improved Alchemy results/notices for stone outcomes, reinforcement, critical and ignore feedback.
- Maximum Plus by item category/group.
- Ticket-based extra Blue/Magic Option grants.

#### F. Live custom scrolls

- Avatar gender switch.
- Job Suit gender switch.
- Guild Devil Flag gender switch.
- Devil/Angel Spirit gender switch.
- Item race conversion between Chinese and European weapon/shield/armor/accessory variants, with degree-aware type selection.
- Job Suit race conversion.
- Job Suit type conversion between Trader, Hunter and Thief.
- Armor set conversion to Heavy Armor, Light Armor or Garment.
- Character race conversion, including model/scale and Guild member-row update.
- Advanced Elixir upgrade.
- Advanced Elixir removal.
- Remove all Blue options from an equipped item.
- Remove all Blue options from a Job Suit.
- Remove maximum-durability option from eligible items.
- Guild Devil Flag Blue upgrades with configured option sets.
- Validation, persistence and no-consumption-on-failure behavior are claimed for the listed scroll flows.
- Supporting data includes item rows, text, tooltip, icons/models and custom tables such as `_CustomGenderSwitch` and `_FlagBlueUpgrade`.

#### G. Party, Guild and Fortress

- Party create/join/matching restrictions by level, state, world and activity.
- Party member details.
- Party master assignment/transfer.
- Party member ping/connection status.
- Party data logger.
- Move-to-party validation to prevent event/dungeon/world bypass.
- Party Unique contribution/kill details.
- Guild creation/membership restrictions.
- Guild leave/change penalties and cooldowns.
- Fortress registration eligibility.
- Fortress reward management and reward history.
- Fortress kill counter.
- High-level Fortress guard spawn correction (listed for 130+ cap).
- `_PartyData` live table: one row per grouped character with party identity, leader status and Job state; update on join/leader change/leave, and designed to work across several GameServers without extra GameServer queries.

#### H. Job System

- Job creation/registration requirements and progression limits.
- Job alias requirements.
- Job Suit wear/remove restrictions and state behavior.
- Trade count limits.
- Trade good and transport behavior/configuration.
- Per-route/per-good extra Gold reward.
- Party-share Job Gold rates.
- Trade goods handling after logout.
- Job death/logout/prohibited-action penalties.
- Movement/teleport/resurrection/logout rules during Job mode.
- Job-vs-normal character interaction rules.
- Old TriJob Trader/Hunter/Thief progression behavior.
- Job EXP gain/loss and possible Job-level loss.
- Same-Job attacks allowed/blocked.
- Job ranking corrections.
- Job alias change Gold cost.
- Job Suit type change scroll.
- Job teleport confirmation.

#### I. PK, PvP and Duel

- PK attack rules, penalties, item drop rules and maximum PK points.
- PK movement restrictions for teleport, Return and transport.
- Automatically apply selected PvP Cape mode in configured worlds.
- Configure monsters participating in cape-combat modes.
- Per-world/per-region PvP rules.
- Different Duel arenas/rulesets, including match, buff, skill and item restrictions.
- Daily opponent limit to prevent repeated rating/reward abuse.
- Win/loss/draw/streak/rating and configured rewards.
- Recover/settle interrupted duels after disconnect.

#### J. Event catalogue and event operation

- Defend the Tower.
- Defend the Castle.
- Survival — Last Man Standing.
- Survival — Free For All.
- Madness Solo.
- Madness — 4 Teams.
- Unique Slayer — STR.
- Unique Slayer — INT.
- Styria Clash.
- Battle Royale.
- Auto Caravan.
- Capture the Flag.
- Battle Arena.
- Roc Event.
- Roc drop ownership (free pickup vs killer-only ownership).
- Automated Bone Roc event/script.
- Custom event registration.
- Participation requirements: level, equipment, party, Job and other conditions.
- Configure event world, region, arena and return location.
- Event entry/exit teleport and return position handling.
- Stage announcements and custom rewards.
- Automatic scheduled event starts.
- Temporary scheduled event monsters.
- In-game event schedule.
- In-game event registration window.
- CTF flag pickup and resurrection-timer fixes.

#### K. Attendance, Battle Pass and Unique/Damage systems

- Attendance calendar with attended-day state.
- One attendance claim per character per day.
- Configurable milestone item rewards and required attendance days.
- Duplicate claim prevention.
- Free/Normal and Premium Battle Pass tracks.
- Per-level Battle Pass EXP thresholds.
- Per-character level, EXP, premium status and claimed reward persistence.
- Custom Unique spawn by world/region and schedule.
- Live Unique enable/disable.
- Duplicate active spawn prevention.
- Custom Unique spawn/kill notices.
- Unique history and last known location.
- Unique target interface.
- Unique drop preview.
- Unique kill logger.
- Live player/party damage meter while Unique is alive.
- Critical/Ignore hit counts where supported.
- Final damage ranking and Party contribution records.
- Rare Drop Notice with separate Star/Moon/Sun toggles, minimum degree, Unique-only mode, custom localized text and shard-wide delivery.

#### L. Chat, Stall and economy

- Chat channel and message behavior configuration.
- Clickable item links in chat.
- Chat timestamps.
- Chat emojis.
- Colored global message items.
- Protected global colors with anti-flood.
- Mute and personal blocking.
- Chat flood protection.
- Custom notices.
- Stall location/region rules.
- Offline Stall.
- Classic Stall Network with Silk-priced stall support.
- Silk rewards while an eligible Stall remains open.
- Market price configuration for custom items/currencies.
- Market appearance colors/titles.
- Lucky Spin reward pool and ticket currency.
- Item-exchange interfaces and race-exchanger behavior.
- Old Item Mall flow.
- Better price formatting.
- Goods CAPTCHA.

#### M. Account, player interface, inventory and automation

- Secondary Password/character access check.
- Achievement system.
- Title Manager.
- Character and Party information screens.
- Event schedule.
- Damage and Unique information.
- Four-page inventory with client/server capacity support.
- Large pet inventory support and full-inventory crash fix.
- Move pet inventory items to player inventory.
- Grab Pet sort/order controls.
- Inventory reordering.
- Best available slot selection across inventory/storage/Guild Storage/stall.
- Inspect target equipment.
- Item comparison.
- Character-bound and account-bound item behavior.
- Second skill bar.
- Missing Party icons.
- Monster HP percentage.
- Auto skill upgrades.
- Auto Mastery.
- Auto STR/INT.
- Auto Vigor.
- In-game Macro with Party behavior.
- Grab Pet item filter.
- Auto Magic Pop.
- Custom fireworks.
- Custom Action buttons.
- Rare-item colored messages/pickup effects.
- Character name/title colors and icons.
- Alternate Login screen.
- Maximum-level icon.
- Website ranking support.

#### N. Custom login screens, stability and crash diagnostics

- Classic login/character-select screen.
- Donwhang (DW) scene.
- Alexandria scene.
- Baghdad scene.
- Custom map location, camera movement, character placement, race idols and Create Character view for each scene.
- Packet-safety handling for invalid requests.
- Duplicate-action protection for attendance/reward/spawn.
- Multi-GameServer synchronization of supported player/event state.
- Persistent event return positions across event/disconnect transitions.
- Interrupted-duel recovery.
- Bounded/controlled database processing.
- Connection/packet/client-action rate protection.
- Configuration validation and cleanup of stale player/event state.
- Green Book correction.
- vSRO 1.188 trade correction.
- Devil enhancement crash fix.
- Snow Shield/Bless Spell teleport-use correction.
- Pet speed and dagger skill correction.
- PvP behavior corrections.
- Stat reset correction.
- Automatic crash `.dmp` creation.
- Fault/component/source location details.
- Exception type, operation and processor state.
- Call stack and packet/operation context where available.
- Character/entity location context.
- GameServer and ShardManager diagnostic coverage.
- Disk-flood protection and troubleshooting/rollback guidance.

#### O. Built-in Macro Bot

The seller also advertises a client-side Macro Bot interface with separately configurable:

- Character Auto Potion (HP/MP).
- Pet Auto Potion.
- Auto Hunt using configured hunting/combat settings.
- Auto Party behavior.
- Auto Alchemy with configured stopping conditions.

This is not the same as the OpenVSRO server-native autonomous AI Player or Offline AutoBot requirement. The OpenVSRO AI must not depend on a separate bot client or emulate this client-side macro architecture.

**Sources:** [vSroMax 2026 sales listing](https://sroway.com/threads/vsromax-filter-protection-management-events-and-custom-systems-vsro-1-188.1334/), [feature mirror](https://www.elitepvpers.com/forum/amp.php?t=5376113) (use the SroWay link as primary; verify mirror URL manually if needed).

### 3.2.5 VSROMAX V2 / VSROMAX V4.x — legacy premium custom vSRO 1.188 package

**Evidence:** HISTORICAL_COMMERCIAL with a 2026 community repost/update.  
**Public references:** [VSROMAX V2 thread on Silkroad Lobby](https://silkroadlobby.com/threads/release-vsromax-v2-the-future-of-vsro188-new-gui-item-linking-new-party-more.31254/), [older Elitepvpers thread](https://www.elitepvpers.com/forum/sro-pserver-guides-releases/4524992-release-vsromax-v2-future-vsro188-new-gui-item-linking-new-party-more.html).  
**Identity caution:** This package includes custom vSRO server/client executables and patches, not merely a standalone filter. Its changelog spans historical V2/V3/V4 releases. The public thread says Premium was monthly-rented and offered unlimited player capacity while public builds were limited (e.g. 50 players). Current service status is not established by the public thread.

#### A. Protection and exploit fixes

- Exploit/packet filter, with an allowlist approach for supported packet types and fixes/blocking for known exploit packets.
- Fixes for notification packet exploits and referenced opcodes `0x7007` and `0x7005`.
- Gateway DDoS auto-block in the historical changelog.
- SQL injection/security fixes, including a later notice of a deep SQL injection fix.
- Character exchange Gold/item duplication fix for public vSRO files.
- Invisible exploit fix.
- Avatar Magic Option exploit fixes.
- Fortress War Guild introduction SQL injection fix.
- Pet HGP duplication/invalid-slot and COS/PC permanent-data failure handling.
- Character/pet world-position and navigation-mesh bypass diagnostics.
- Additional crash/corruption fixes for Devil/Angel Spirit MagicStone, Roc teleport gate, SML2 tags, pet inventory, trade goods and notification fan-out.

#### B. Core gameplay/client improvements

- Original cape PvP system.
- Old/classic Trader-Hunter-Thief TriJob system (present in some historical versions; removed from v4.4 according to the release notes).
- Reset Stats scroll.
- Reset all SP of enabled skills scroll.
- Client rendering continues while `sro_client.exe` is minimized/backgrounded.
- Old Stall Network with stated duplication fix.
- Improved shop/tooltip price commas and Gold colors.
- Launcher auto-close after client begins loading.
- Character-lock system with character PIN/lock/unlock commands.
- CTF GM command set for registration start/end, match start/end and stopping/kicking out participants.
- GM command to retrieve selected object's maximum HP.
- Configure CTF win rewards and per-kill rewards.
- Auto-login queue when server is full (reported as premium/extra one-time charge in an older changelog).
- Server list name color/capacity status display and online/max capacity.
- Party leader on map/minimap (reported as Premium/extra one-time charge in a historical changelog).
- Configure maximum Job level through client Type.txt in an older release.
- Oldschool/classic client appearance and character look changes are referenced by videos/changelog; exact full scope is not consistently described.

#### C. Premium-only / paid add-on features explicitly mentioned

- Item linking in chat.
- Unlimited player capacity (compared to a public build limited to 50).
- Optional HWID DLL integration, only if the customer owns the HWID DLL source code.
- Two pet pages without a database modification, in a later changelog.
- Multi-language support for chat, stall titles and other text.
- Multi-modules on one machine/single IP, with certification-route/C10 fixes.
- Infinity Arrows support.
- Support for an external eFilter by Muhab is mentioned as a compatibility claim, not evidence that eFilter itself is part of VSROMAX.
- Auto-generated Title System.
- Equipment set exchange/conversion, with Armor ↔ Protector shown as an example.
- Chat logs, Unique kill logs and custom Astral-failure-plus behavior are mentioned as paid/add-on requests in historical discussion; exact version/licensing differs.

#### D. Logging and database/server quality

- Chat logs for Whisper, Global, Academy, Party, Guild, Union and all chat channels in historical updates.
- Unique kill logs in the database.
- Dungeon/world instance logs for Create Dungeon, Enter Dungeon and Kill Unique Monster.
- Database execution change to SQLExecDirect/client cursor in one historical release for load/performance.
- Party Monster count/percentage controls in server configuration.
- Server level cap and CH/EU mastery caps in server configuration.
- Party EXP distribution corrections.
- Silk consumption formula correction.
- Party monster despawn lifecycle fix.
- SQL patches for SRO_VT_SHARD and SRO_VT_LOG were required by different historical versions; these must never be transplanted without schema review.

#### E. Party, pets, trade and server compatibility

- Party matching CAP limit correction.
- Party EXP distribution corrections.
- Party monster spawn settings and lifecycle corrections.
- Trade pet/Fellow Pet coexistence behavior corrections.
- Job-mode restrictions on riding a Fellow Pet while a Trade Pet is active.
- Trade pet inventory quantity UI and buying crash fixes.
- Multi-module same-machine support.
- Bot compatibility claims for SBot/MBot are historical and must not be implemented as part of OpenVSRO's native architecture.

**OpenVSRO rule:** Do not copy its custom EXEs, packed client, server patches, SMC patches, proprietary data or SQL patches. Reproduce only desired observable functionality through the native OpenVSRO source after compatibility analysis.

### 3.2.6 F8Filter — historical paid vSRO protection/filter service

**Evidence:** HISTORICAL_COMMERCIAL.  
**Public reference:** [F8Filter vSRO Exploit and DDoS protection thread](https://www.vsro.org/konular/f8filter-vsro-exploit-ve-ddos-koruma-yontemleri.6254/).  
**Historical sales claim:** public 2020 thread advertises 2,000 TRY/month plus 5% of game revenue. Later community discussion suggests the service may have become inactive after 2021; current availability is not verified.

#### Publicly described features

- vSRO-focused exploit and DDoS protection.
- Hide/protect the real server IP by providing alternate addresses to place in client Media.
- Web portal for changing server settings, including PC limit.
- Vendor-managed adjustment of GameServer, ShardManager and Client configuration.
- Toggle supported server features on/off through the website and apply them to the game.
- Start/restart/stop requests for the server/filter from the F8 website/tooling.
- HWID and IP bans through an F8 Tool.
- Certification/API identity with public and secret keys.
- Licensing/certification URL/image for public proof of an active license.
- Battle Royale event through an F8 database scheduler.
- Survival/Free-for-All event through scheduler.
- Survival Arena maximum kill/score limits per HWID.
- Community-reported oldschool features include old Item Mall, old options, old chat lamps and old quests, but this is not a complete vendor-published feature list and must be treated as unverified community testimony.

**Do not assume F8Filter still has a working/current service.** Keep it as historical design reference only unless a current vendor confirms availability.

### 3.2.7 TGuard — current commercial lead, incomplete public feature information

**Evidence:** UNVERIFIED_LEAD / VENDOR_SALES_LISTING.  
**Public reference:** [TGuard vSRO security advertisement](https://srocave.com/konular/sunucunuz-bizler-ile-guvende-silkroad-sunucunuz-icin-zirve-guvenlik-t-guard-vsro-ile-tanisin.3759/), [community guard directory](https://www.oyunforums.com/bolum/vsro-guard-bilgi-sistemler.219/).

- A TGuard-branded vendor account advertises a vSRO server security/protection service and invites server owners to register/contact the vendor.
- The public advertisement says the product is continuously updated, but it does not provide a sufficiently detailed feature list to enumerate all capabilities.
- Do not infer that it includes a specific DDoS system, anti-bot, events, client UI or SQL trigger system unless its vendor supplies a technical catalogue or live demonstration.
- Record as an additional product to investigate if contact/demo evidence becomes available.

## 3.3 Historical, community or adjacent references — not counted as currently verified paid filters

These references are valuable for broader feature discovery, but must be separated from the current paid-filter comparison.

### 3.3.1 WFilter — historical Premium packet filter; later released free source

**Evidence:** HISTORICAL_COMMERCIAL + later COMMUNITY_RELEASE.  
**References:** [WFilter product thread (historical Premium pricing)](https://silkroadlobby.com/threads/release-wfilter-vsro-packet-filter.30677/), [2026 full-source release](https://www.vsro.org/konular/release-wfilter-full-source-code-release.18916/).

Historical commercial post described free and full Premium editions, with Premium advertised at $25/month and free edition having time-unlimited connection availability but fewer features. A later 4 August 2026 post states the developer released the full source for free. Therefore, use it as a feature benchmark, not as a currently verified paid-only service.

#### Public feature inventory from the 2026 source-release post

- Login/server settings: custom server name, online-player cap, fake player display/system, CAPTCHA enable/disable, clientless-client controls and excluded-account list.
- Delays/cooldowns for Global chat, Reverse Return Scroll, Resurrection Scroll, Stall, Exchange, Berserk, Restart and Logout.
- In-game level/cap controls: maximum item Plus, Devil Plus, Guild members, Union guild count, Arena/CTF minimum registration level and minimum levels for Global, Reverse, Stall, Resurrection and Exchange.
- Billing server instead of IIS.
- Account IP limits.
- Job restrictions: Reverse, Resurrection, Berserk, Trace, Premium Return Scroll, Premium Reverse Scroll and Pet Ride.
- Academy Create/Invite/Join/Ban/Leave settings.
- Fortress War restrictions for Resurrection, Berserk, Trace, Pet Ride and configured scroll Item IDs.
- AFK disconnect.
- GM Console controller.
- Silk per Hour.
- Bad-word/chat controls.
- Security: ban exploiter IP, GM-only logins, IP/PC limits.
- Packet, user and character logs; later Premium thread also lists character chat logs.
- Exploit fixes listed for Invisible/Invincible, MagicOpt, CharName injector, disconnect player exploit, Guild message SQL injection and IWA.
- Proxy support, exploit/flood protection and maximum connection-per-IP controls.
- Premium-only additions in the 2026 summary: advanced exploit/flood protection; account-PC, CTF, Fortress, FGW, BA, Job and PvP PC limits; bot-detection restrictions against event registration and Alchemy; Job anti-cheat skill/Trace limits; Fortress resurrection/Trace/skill restrictions; AFK removal in BA/CTF; Silk/hour minimum level; chat logs; Agent support for 1X++.

### 3.3.2 NaviFilter — legacy filter with historical Premium feature set; current shared build is cracked/leaked

**Evidence:** HISTORICAL_COMMERCIAL + COMMUNITY_RELEASE (current shared build is labelled crack/leak).  
**References:** [NaviFilter original release thread](https://www.elitepvpers.com/forum/sro-pserver-guides-releases/4246486-release-navifilter-advanced-packet-filter.html), [2026 cracked release post](https://www.vsro.org/konular/release-crack-navifilter-free-premium-features-included.17248/).

#### Publicly described free/base feature set

- Game/server settings: Server Name, ShardID, fake player system, maximum players, remove CAPTCHA, remove GM auto-invisible.
- Delay controls: Exchange, Stall, Logout, Restart, Reverse, Global and Berserk.
- Server limits: Guild member cap, Union cap, item Plus cap, minimum level for Reverse/Resurrection/Global/Stall/Exchange/Berserk/BA/CTF/PvP.
- Billing server instead of IIS.
- Account IP limit.
- Job-mode restrictions: Reverse, Resurrection, Exchange and Berserk.
- Fortress restrictions: Exchange and Trace.
- AFK auto-disconnect.
- GM Console Controller.
- Silk per Hour.
- Bad-word chat filtering.
- Academy create/invite controls.
- Security: ban exploiter IP, GM-only login.
- Packet, user and character logs.
- Fixes claimed for Invisible/Invincible, MagicOpt, Charname injector, Disconnect exploit, Guild message SQL injection and IWA.
- Proxy support, exploit/flood protection and per-IP connection limit.

#### Historical Premium features

- Advanced exploit protection.
- Advanced flood protection.
- Account PC, CTF PC, Fortress PC, FGW PC, BA PC, Job PC and PvP PC limits.
- Bot detection restrictions for Arena/CTF registration and Alchemy.
- Job anti-cheat restrictions for Trace and skills.
- Fortress restrictions for Resurrection Scroll, Trace and skills.
- AFK disconnect in BA and CTF.
- Silk per Hour minimum level.
- Chat logs.
- Agent support (1X++ according to the release post).

**Safety/licensing warning:** the 2026 source is described as a cracked NaviFilter package, and the original developer is listed as unknown. Do not download, deploy, execute, or use leaked/cracked binaries as a source of truth. Use only the public feature descriptions as historical research.

### 3.3.3 Z-Filter — Beta/community filter reference

**Evidence:** COMMUNITY_RELEASE / BETA.  
**Reference:** [Z-Filter release thread](https://silkroadlobby.com/threads/release-z-filter-packet-filter-vsro-files-anti-exploit-beta.31275/).

The public Beta description covers packet filtering and anti-exploit ideas, login display/captcha controls, GM visibility and private GM authorization, Job restrictions, event-region restrictions for BA/CTF/FGW/Jupiter/Fortress, bot controls, region-level function restrictions, auto PvP, level/delay controls, chat/hate-word filtering, PC/IP/Guild/Union limits, item lock/anti-scam, teleport block lists, per-item Plus limits, AFK bubbles, hourly Silk/Gift/Silk Points/coin/global-scroll rewards and Alchemy notices. This is not counted as a verified paid commercial filter.

### 3.3.4 STFilter — community/free filter reference

**Evidence:** COMMUNITY_RELEASE.  
**Public community descriptions** mention Party icons, blocking Party joins, Pet Filter, live-stream GUI, Item Points, Reverse Scroll behavior, HWID ban, anti-PhBot/exploit/packet filtering, online rewards, Unique rewards, colored Globals, auto HP/MP, custom titles, triggers and Discord API. Treat this as a feature-discovery reference only; do not classify it as a paid filter without new licensing evidence.

### 3.3.5 Adjacent editor/control tools — not packet filters

A standalone game-content editor or remote administration application may connect to vSRO and TGuard or another Guard, but it is not itself a packet filter. Do not combine its editor modules with filter-specific feature claims. Evaluate adjacent tools separately if the OpenVSRO project later needs content authoring or remote deployment.

## 3.4 Comparative feature matrix — systems found across products

This matrix consolidates repeated patterns. It is a discovery index, not a claim that every product supports every item.

| System family | Publicly documented feature groups |
|---|---|
| Network/edge protection | DDoS mitigation, proxy/front-door listeners, hidden origin IP, packet/opcode validation, exploit/flood protection, connection/packet/byte rate limits, per-IP connection limits, temporary/permanent IP bans, firewall integration, multi-filter deployments |
| Identity and access controls | IP limits, PC/HWID limits, account-PC, region/world/activity limits, exceptions for cafés/shared networks, known-IP/HWID linked-character lookup, GM IP/HWID allowlists, premium login priority, secondary PIN/account lock, locked items, GM-only login |
| GM/admin operations | Live item/Gold/Silk delivery, teleport/warp, revive, disconnect, spawn/remove monster, title/name-color changes, console commands, delegated assistant roles, button-to-command GUI, maintenance mode, authorized editor teams, logs and online views |
| Gameplay caps and restrictions | Maximum level/mastery, Guild/Union caps, Gold/stall caps, inventory/storage/pet pages, per-item Plus caps, per-region/world restrictions, per-character/PC limits, item/skill blacklists and whitelists |
| Region/world groups | Groups of worlds/regions, overlapping-group validation, per-group PC/IP caps, hiding names, forced Cape/suit groups, Player/Race/Party/Guild/Union/Cape combat relations, multi-event counters and multiple scoreboards |
| Skill/combat integrity | Full animation/action-time enforcement, anti-Imbue exploit, skill/Item usage restrictions, action cooldowns, PvP/Job/region-specific skill rules, Unique race/stat/job eligibility, mob attack policy |
| Item/cooldown rules | Unbreakable cooldowns, job-only cooldowns, shared cooldown groups, persistent/lifetime cooldowns, PC-shared cooldowns, combat/safe-zone/job conditions, dropping restrictions, region-specific restrictions, scroll-use hooks |
| Alchemy | Plus rates, Elixir/Powder rates, fuse time/instant fuse, advanced Elixir/Element/Stone restrictions, Astral fallback, Immortal requirements, per-item Plus caps, Devil caps, item-specific enhancement settings, extra Blue options, Auto Alchemy, Auto State Stone, Alchemy logs/notices |
| Item transformation/custom scrolls | Gender/race changes, armor-set conversion, Job Suit type changes, avatar/spirit/flag conversion, Blue removal, durability-option removal, advanced Elixir upgrade/removal, flag upgrade, live update without relog, persistence/relog safety |
| Job/trade controls | Job IP/PC split, Trader/Hunter/Thief restrictions, alias requirements, suit wear/remove, trade counts, transport restrictions, town-safe goods rules, Return/Reverse/Trace/Exchange/Resurrection/Berserk/Pet/Skill restrictions, Job cooldown/EXP/penalties, route rewards, caravan escorts and job-specific notices |
| Party/social | Party size/matching, invite/join rules, party leader transfer, party member info/ping, Party Monster spawn rules, map/minimap markers, live Party table, target support, party DPS, chat logs, item links |
| Guild/Union/Fortress | Guild/Union caps and leave penalties, Guild point calculation, Guild storage restrictions, Fortress registration/eligibility, taxes/treasury, guard spawn fixes, kill/heart counters, Guild name visibility/colors, alliance/Union chat limits |
| Events | CTF, BA, Fortress tools, Event Register, Event Calendar, Battle Royale, Survival/LMS/FFA, defense/tower/castle, Madness, Unique Slayer, Styria Clash, Roc/Bone Roc, Auto Caravan, Trivia, Hide & Seek, Search & Destroy, Kill GM, Lucky Party, Alchemy challenges, scheduled Uniques, linked schedules, temporary event mobs |
| Unique/boss systems | Timed/configured spawns, random/fixed points, live enable/disable, spawn/death notices, unique history/location, target indicator, drop preview, last hitter/contribution, top damage/DPS, crit/ignore count, per-Unique points and eligibility rules |
| UI/QoL | Main menu, shortcut icons, Icon/Title/Hwan/Tag inventories, colored names/titles/guilds/globals, event schedule, register window, custom charts, dynamic rankings, Grant Name UI, browser, changelog, 2nd quick bar, oldschool mode, live model/glow/gender switchers |
| Player automation/QoL | Auto Potion, pet potion, Auto Hunt/Macro, Auto Party, Auto Mastery/Skill, Auto Stat, Auto Equipment, Auto Vigor, Pick Filter, Auto Magic Pop, Auto Alchemy, pet sort, inventory/storage sort, item comparison, party cooldown ping |
| Economy/rewards | Silk per Hour, online time rewards, Attendance Calendar, Battle Pass, Item Chest, Lucky Spin/tickets, item exchange, Stall Network, Silk-priced/offline stalls, item chest/mail, rarity notices, currency prices, transaction captcha |
| Logs/diagnostics | Login/logout, packet, chat, kill, unique, PK state, teleport, party, job, item mall/NPC, alchemy, attendance, reward, stall lifecycle logs; crash dumps/call stacks/packet context; exception reason; configuration validation |
| Developer extensibility | SQL triggers, request/completion hooks, SQL-backed UI actions, conditional rules, command queues, planned/scheduled queues, editable multilingual texts, client resource/PK2 patch management, SQL integration tables |

## 3.5 Comparison against the existing OpenVSRO Master Specification

The existing Master already includes large feature domains for Core Server Management, Native Player Menu/UI, Character and Account Services, Economy, Items, Alchemy, PvP, Job/Trading, Uniques/Bosses, Events, Guild/Union, Fortress/Territory, Quests, Achievements, Battle Pass, Attendance, Rankings, Dungeons, NPC/World, Marketplace/Stalls, Teleport, Party/Social, Cosmetics, Mail, Notifications, Native AI, Offline AutoBot, Mercenaries, Living World, Crafting/Gathering, Collections, Scheduler, CPM and SQL persistence. Part 2 also includes Magic Pop Auto Play, RGB Names, Silk Stall, Reverse Scroll party movement, GM action runtime and the Native GM UI Panel.

Therefore, do not append a second copy of those broad systems. The following items are **candidate additions or detail expansions** because public paid-filter documentation makes them explicit and the existing Master does not yet spell them out at the same granularity. The Agent must perform an exact overlap check before promoting each candidate into implementation.

### A. Feature groups that appear already covered broadly — verify implementation detail, do not duplicate

- Unique history, spawn notices, kill notices and damage/DPS rankings.
- Dynamic rankings, attendance, achievements, Battle Pass and Item Chest.
- Reverse-to-party member and saved location.
- Silk Stall/Stall Network, Marketplace and online/offline rewards.
- Character name/title/Guild color and UI icons.
- Job restrictions, region restrictions, cooldowns and PvP/event controls.
- Custom events, scheduled Uniques, CTF/BA, event timers and score counters.
- GM live actions and CPM administration.
- SQL database forensic audit and per-feature Database Impact assessment.
- PK2/resource inventory and feature-specific asset impact assessment.

### B. Detail expansions recommended because they are not sufficiently explicit yet

1. **Network edge protection profile:** protected Gateway/Agent/Download public listeners, origin-IP shielding, proxy redirection, packet/byte rates, per-listener connection caps, runtime bans, firewall escalation and multi-filter state.
2. **Advanced account/identity correlation:** known-IP/HWID history, linked-character lookup, account-PC controls, trusted device exceptions and premium login priority.
3. **Delegated GM/editor security:** authorized GM IP/HWID, assistant roles with narrowly scoped permissions, multi-user editor access without sharing owner credentials, automatic GM visibility and GM local-chat restrictions.
4. **Region/World Group Policy Engine:** named groups, group conflict validation, multi-event isolation, per-group suit/cape mode, automatic cape allocation, hidden identity and group-bound scoreboards.
5. **Full Skill Animation Integrity:** enforce minimum valid action/animation timing using actual skill reference/action metadata; avoid adding arbitrary extra skill delay; test Imbue/skill-chain cases.
6. **Per-action restriction matrix:** global/world/region/Job/combat/safe-zone/PK/event-specific restrictions for every relevant item, skill, teleport, return, reverse, resurrection, exchange, stall, pet, party and equipment action.
7. **Cooldown policy engine:** default, job-only, combat-only, safe-zone, region, account/PC-shared, item-group and persistent/lifetime cooldown variants.
8. **Item transformation scroll framework:** configurable source/target item mapping, race/gender/armor/job-suit conversion, validation, no-consume-on-failure, inventory/equipment consistency, relog safety and native PK2 resource package.
9. **Advanced Alchemy policy framework:** per-item/category/plus/elixir/powder rates, Immortal/Astral fallback, advanced elixir and stone restrictions, ticket-based extra Blues, automatic alchemy with hard stop conditions.
10. **Player QoL client pack:** Auto Potion, Pet Auto Potion, Auto Equipment, Auto Vigor, Auto Stat, Auto Mastery/Skill, Auto Sort for inventory/storage/pet/Guild storage, Best Slot placement, second hotbar, monster HP%, Unique target, cooldown ping and item comparison.
11. **Party live state and tools:** live party data table across multiple GameServers, leader transfer, member ping, party-match join/creation validation, Party Monster thresholds and Party map/minimap display.
12. **Detailed Job integrity policy:** no same IP/PC cross-job role, role-specific return/instant return, trace, skills, pets, skill-up, Berserk, exchange, resurrection, teleport sequencing, caravan NPC spawn controls and safe-vs-normal caravan distinctions.
13. **Account/character lock:** secondary PIN lifecycle, account-vs-character lock scope, locked item/Silk protection, trusted-device challenge and recovery/audit trail.
14. **Event isolation and fairness:** event-zone grouping, equalized visual appearance, name/title/Guild/effect hiding, team assignment, 4-column counters, per-HWID score cap, AFK checks and safe return-position persistence.
15. **Custom live ranking/scoreboard builder:** user-defined fields, multiple tabs/columns, top-N, self-rank, updates, group/world binding and source event triggers.
16. **Live command/action framework:** distinct validated commands for client/UI actions versus GameServer world actions, planned/scheduled queues, idempotency, result reporting and audit.
17. **Developer event hooks:** request vs completion triggers, SQL-backed custom buttons, Global/Chat/Party/Job/Unique/Teleport/Alchemy/NPC/ItemMall/Stall/Attendance/Quest event hooks, plus conditional rules.
18. **Crash/production diagnostics:** automatic dumps, exception/callstack/source module, server/character/entity location, triggering packet/operation, queue/DB state and bounded log retention.
19. **Server list/login experience:** configurable server name, live/capped display count distinction, online/max capacity display, fixed-image-code autofill only for supported test/live policy, mandatory account PIN and safe Beta-only temporary logins.
20. **Oldschool compatibility pack:** optional legacy EXP bar/underbar/sidebar, classic login scene, old Item Mall, old options/chat lamps/quest presentation where source/assets exist and the project explicitly wants that mode.
21. **Guild GP economy control:** optional disabling of automatic Guild Point addition from mob-generated SP when applicable to the actual vSRO source.
22. **NPC/monster special policy:** configurable NPC services, monster damage modifiers such as one-damage/structure behavior, Giant Mob control and party spawn conditions.
23. **Login scene/resource customization:** complete scene composition (map, camera, character placement, race idols, Create Character stage), not merely swapping a background bitmap.
24. **Rare drop announcement engine:** grade/seal (Star/Moon/Sun) thresholds, Unique-only option, language-correct item/monster names and shard-wide delivery.
25. **Stall/economy transaction verification:** trade CAPTCHA before sensitive actions, seller/buyer confirmation, transaction references, audit hooks and idempotent settlement.

## 3.6 Additive candidate feature domains for the OpenVSRO catalog

The domains below are new candidate requirements drawn from the research. They must be appended after Domain 41 only after the Agent verifies exact overlap with current features. If an existing domain already fully implements a candidate, map the candidate to that Domain ID instead of creating duplicate code or duplicate database objects.

### 42. Network Edge Protection & Packet Integrity

- Protected public listeners for Gateway, Agent and Download services.
- Hide original backend service IPs from player-facing connection metadata.
- Native protocol-aware packet validation.
- Allowed-opcode policy and disallowed-opcode blocking.
- Opcode/action-specific rate limit and cooldown.
- Per-connection packet/byte rate control.
- Per-IP connection-attempt rate control.
- Per-listener concurrent connection cap.
- Per-IP concurrent connection cap.
- Runtime temporary bans and expiry.
- Persistent IP/HWID ban lists where justified.
- Trusted IP/HWID allowlists and bypass rules.
- Optional host-firewall escalation after validated abuse.
- Flood/exploit telemetry and reason-coded blocks.
- Multi-node filter/edge configuration replication where the OpenVSRO deployment requires it.
- Health/readiness checks for protected listeners.
- Fail-closed/fail-open policy explicitly documented for Filter/edge outage.
- Do not deploy as an opaque external paid-filter dependency; implement an independently designed OpenVSRO-native protection boundary appropriate to the real network topology.

### 43. Advanced Identity, Session and GM Access Control

- Global, account, PC/HWID, IP, character, world, region and activity connection policies.
- Internet-café/family/shared-IP exceptions with audit reasons.
- Trusted device registration and account recovery workflow.
- Known IP/HWID history linked to characters and accounts.
- Search all characters previously seen from a selected IP/HWID.
- Secondary account/character PIN with rate limiting, secure storage, recovery and audit.
- Character/account item lock and protected-currency lock.
- GM access allowlist by IP and device.
- GM auto-visible policy and explicit safe visibility override.
- Block GM local chat when configured.
- Premium/priority login admission only when explicitly configured and non-abusive.
- Delegated GM Assistant roles with permission scopes such as notice-only, player-inspection-only or event-operator-only.
- Multiple CPM operators/editors with individual accounts, MFA and no credential sharing.

### 44. Region, World and Event Group Policy Engine

- Define named world/region groups.
- Assign explicit regions to groups and optionally default the full world to one group.
- Detect cross-group region overlap/conflict before activation.
- Each group has independent IP/PC caps, rules and runtime state.
- Multiple simultaneous event instances can use separate groups and scoreboards.
- Apply restrictions independently for AFK, Berserk, pets, Trace, Return, Reverse, Exchange, Resurrection, Job change, Party, Dress/Equipment change and other supported actions.
- Group by Player, Race, Party, Guild, Union or Cape/suit.
- Auto-assign an event cape/suit and optionally prevent cape switching.
- Support multiple invisible/hidden group identifiers only if the original game protocol/client can represent them safely.
- Hide character and Guild names per event group.
- Apply Skill and Item allowlists/denylists per group.
- Force PvP/suit eligibility when entering the group, including when the player walks in rather than teleports.
- Multi-tab, multi-column scoreboards bound to the group.
- Restore original character mode/appearance/position safely when leaving.

### 45. Skill Timing, Action Validation & Cooldown Integrity

- Enforce valid skill/action timing from actual vSRO skill/action metadata.
- Prevent overlapping skill execution before animation/action completion.
- Prevent Imbue timing exploits and skill-state desynchronization.
- Do not add an arbitrary extra delay if the game action metadata already defines the legal interval.
- Global/world/region/Job/combat/safe-zone/event skill restrictions.
- Per-skill, per-item, per-group and per-PC cooldown policies.
- Persistent cooldowns surviving relog where explicitly configured.
- Shared cooldown groups for multiple items/actions.
- Teleport sequencing delay between region transitions.
- Reverse/Return/Resurrection and instant Return restrictions by Job role.
- Validate target, weapon, range, MP, status, required state and learned skill before dispatch.
- Log rejected skill/action requests with an explicit reason and source evidence.

### 46. Player Client Quality-of-Life Pack

- Improved Auto Potion for character HP/MP and pet HP/HGP, with configurable thresholds and supported potion categories.
- Auto Vigor/recovery item selection.
- Auto Stat (STR/INT allocation profile).
- Auto Mastery and Auto Skill upgrade in priority order.
- Auto Equipment by profile, degree, race/class, plus/blue/required stats, with trigger on login/teleport/manual activation where supported.
- Auto Sort for character inventory, storage, Guild Storage and Grab Pet inventory.
- Safe stack merging and no item ownership/slot corruption.
- Best available slot placement for Inventory/Storage/Guild Storage/Stall operations.
- Extended pet inventory capacity only when server and client are both safely updated.
- Move item from pet inventory to player inventory.
- Additional pet inventory pages when supported by source/client and DB.
- Pet starvation toggle as a configurable server rule.
- Pet filter by item type, degree, rarity, item ID and custom list.
- Second quick-slot bar with independent pages and key bindings.
- Monster HP percentage display.
- Unique target display.
- Skill cooldown ping to party by clicking a skill.
- Buff icon spacing/visual arrangement.
- Ignore-damage notification where server combat data exposes it.
- Item comparison and target equipment view.
- Tooltip width, price formatting and text/locale options.
- Client title, windowed/zoom options and background rendering behavior only when compatible with the original client.
- All controls must remain optional and compatible with the no-DevKit/no-injection client requirement.

### 47. Advanced Job & Caravan Integrity

- Prevent conflicting Trader/Hunter and Thief roles on one IP/HWID/account where configured.
- Per-role restrictions for SkillUp, Berserk, Grab Pet, Attack Pet, Trace, Return, Reverse, Exchange, Resurrection, Skill use, Pet Ride and teleport.
- Different policies for Trader, Hunter and Thief rather than one shared Job rule.
- Distinguish instant Return from ordinary Return Scroll.
- Sequential teleport delay across region transition NPCs.
- Normal caravan versus Safe Caravan skill/scroll rules.
- Block NPC Thief/Hunter spawn during caravan where configured.
- Show Guild name during Job mode when allowed.
- Trade goods buy/sell request and completion validation.
- Goods ownership/drop/logout/death policies.
- Trade count and route rewards.
- Job EXP gain/loss/level-down policy.
- Same-job combat policy.
- Job alias change cost and suit type conversion.
- Party share of Job Gold and reward accounting.
- Job disconnect and interrupted caravan recovery.
- AI Trader/Hunter/Thief characters must use the same policy layer as human players while being explicitly exempt from third-party bot detection.

### 48. Expanded Event Operations & Competitive Telemetry

- Event register window and event calendar/mini-calendar.
- Solo/Team/Party/Guild/Union event-zone isolation.
- Event preconditions: level, equipment, Job, party, Guild, account/PC, item and entry limits.
- Per-HWID/PC score/kill caps.
- Event AFK detection and removal.
- Equalized character appearance and hidden identity options.
- Multiple simultaneous scoreboards, with configurable columns and ranking fields.
- Self-rank display and top-N rankings.
- Per-region/global event timers and linked warning sequence.
- Scheduled event commands/temporary mobs.
- Safe return position captured before event entry and restored after exit/disconnect/restart.
- CTF flag pickup validation and resurrection-timer enforcement.
- Battle Arena/CTF win/lose/draw reward hooks.
- Duel match and interrupted-match settlement.
- Defense events, Madness, Unique Slayer STR/INT, Battle Royale, Auto Caravan, Roc/Bone Roc, Survival/LMS/FFA and other events only where selected/implemented.
- Event participation and reward idempotency keys.

### 49. Live Admin Command Bus & Developer Integration

- Shared validated operation service for CPM, in-game GM UI and server scheduler.
- Distinguish client/UI messages from GameServer world actions.
- Server-side commands for item delivery, Gold/Silk, teleport, revive, spawn/despawn, character operations and event operations.
- Request-time validation and completion-time audit.
- Button-backed command builder (no need to manually write raw SQL/commands for ordinary GM actions).
- SQL-backed extensibility hooks for developers, but with queued/asynchronous processing and strict budgets.
- Conditional rules (`if/then`) for allowed event and gameplay automation.
- Planned commands with timestamp, expiry, retry and idempotency.
- Trigger enable/disable by stable Feature ID.
- Trigger category coverage for login, character selection/live data, body state, NPC buy/sell, item mall, chat/global, party matching/join/leave, skill scroll, alchemy success/failure, stalls, trade goods, Job join/leave/EXP, teleport, Reverse/Return, Unique spawn/kill, event register/cancel, CTF/BA, Dungeon entry, quest acceptance, attendance, revive, custom title, kill logs and startup.
- Multi-GameServer target routing and correct character ownership.
- No SQL stored procedure may block a world tick; use bounded queues and observable completion state.

### 50. Production Diagnostics, Telemetry & Stability

- Automatic crash dump on unhandled server/client/management-process faults where platform allows.
- Exception type/code, thread, module, source file/symbol where available, call stack and fault address.
- Character/entity/region/world/party/job/event context at failure time where safely available.
- Packet/opcode/action context with credentials and sensitive payloads redacted.
- GameServer, ShardManager, Agent, Filter/edge and CPM health status.
- Startup/shutdown and login/logout reason logs.
- Per-player input/output/disconnect reason view.
- Packet, operation, database and queue metrics.
- Duplicate reward/item/payment detection.
- Queue backlog, retry count, dead-letter/failure inspection.
- Multi-GameServer consistency checks.
- Log retention/rotation and disk-flood protection.
- Safe rollback and crash reproduction package.
- Do not log passwords, PINs, account secrets, authentication tokens or raw sensitive personal data.

### 51. Login, Character Selection & Oldschool Compatibility

- Server display name and online/max capacity presentation; distinguish displayed cap from true admission limit.
- Explicit true capacity enforcement separately from cosmetic display.
- Optional fixed image-code autofill only for controlled environments where the server explicitly uses a fixed code; never weaken production authentication by default.
- Mandatory account PIN policy and safe Beta/test login mode with a forced-off production gate.
- Premium login priority policy, if used, must have fairness/anti-lockout safeguards.
- Custom character-select/login scene pipeline (map, camera, character location, race idols, selection camera and Create Character view), not only background image replacement.
- Optional Classic/Donwhang/Alexandria/Baghdad scenes only if licensed/available assets and actual client loader support are verified.
- Oldschool compatibility options: classic EXP bar, underbar, sidebar, old Item Mall, old options, chat lamps and legacy quest presentation only after source and PK2 audit.

### 52. Item Delivery, Chest, Customization & Transformation Framework

- Online/offline item delivery through one server-authoritative reward service.
- Item Chest and pending reward mailbox.
- Delivery retry and failed delivery recovery.
- Do not rely on player inventory free slots for queuing a reward; validate capacity at claim/placement time.
- Custom title, icon, tag, Hwan and Hwan-color inventories, including temporary entitlements.
- Custom action buttons and SQL-backed actions.
- Auto title system where supported.
- Job Suit/Armor/Protector/appearance set conversion via validated items/scrolls.
- Race/gender/Job suit conversion framework with item mapping data.
- Magic-option and Blue option management.
- Rare item/Seal drop announcements by grade/type and localized names.
- Bound account/character items.
- Item ownership/transfer audit.
- All item conversions must be transactional, no-consume-on-failure and safe through relog/server restart.

### 53. NPC, Monster & World Policy Configuration

- Region/world-specific NPC service enablement and NPC feature additions where native vSRO architecture permits.
- Monster attack/targeting restrictions by player, world, region and event state.
- Configurable monster damage behavior (including one-damage/structure-like modes) only for explicitly designed mechanics.
- Party monster spawn thresholds and lifecycle management.
- Giant Mob cancellation/control.
- Remove selected buffs when entering configured worlds.
- Weather/rain/snow control with intensity, persistence and restart semantics.
- Pet/Fellow/Transport access policy by region/activity.
- Unique-specific STR/INT/race/Job/level-difference eligibility and mob whitelist/blacklist.

## 3.7 Feature implementation contract after paid-filter research

Every feature discovered in Part 3 must be processed as follows:

1. Assign the next stable Feature ID using the project's existing registry and naming convention. Reuse an existing ID when the same feature is already represented; do not assume a numeric range or create duplicate IDs.
2. Record the exact product/source that advertised the feature and the evidence class.
3. Mark the feature as one of:
   - `NATIVE_EXISTING_AND_VERIFIED`
   - `NATIVE_EXISTS_BUT_INCOMPLETE`
   - `NATIVE_EXISTS_BUT_BROKEN`
   - `NEW_CUSTOM_FEATURE_CANDIDATE`
   - `NOT_APPLICABLE_TO_OPENVSRO`
   - `REQUIRES_SOURCE_OR_DATABASE_EVIDENCE`
4. Compare with all existing Domains 1–41 and any later domains to prevent duplicate work.
5. Identify actual GameServer/ShardManager/Client source owners and packet flow.
6. Identify the exact SQL `.bak` source database and required tables, stored procedures, triggers, reference data, constraints and transactions.
7. Identify exact PK2 archive/internal resource paths, or document a source-only/no-new-asset reason.
8. Identify whether the feature requires Client, GameServer, ShardManager, SQL, protocol, PK2, CPM or GM UI changes.
9. Implement the backend first; add UI only after the action is functional.
10. Add server-side permission, idempotency, audit, error reporting and recovery.
11. Test on isolated development DBs and clean client packages.
12. Record test evidence, feature status and limitations.

## 3.8 Non-negotiable OpenVSRO adaptations

- Do not copy or reuse proprietary paid-filter source, binaries, packet tables, private SQL schemas, client patches or PK2 assets.
- Do not install these products into OpenVSRO as dependencies.
- Do not copy their WebPanel/SMC-dependent execution models. OpenVSRO management is the user's standalone `OpenVSRO.ControlPanel.exe`; SMC is not used for the new systems.
- The GameServer remains the authoritative gameplay runtime. Closing CPM must not stop AI, AutoBot, scheduler or world simulation.
- The original `sro_client` uses native UI/resource architecture. No DevKit, injected DLL, Detours, memory hooks, packet proxy, external overlay or external bot client.
- A filter anti-bot feature in a commercial product must not accidentally classify the project's own authorized server-native AI Player or Offline AutoBot as a third-party bot. Native AI controllers need explicit server-owned identity/control state and policy exceptions.
- Client-side animation shortening is visual only where appropriate; it must never bypass server cooldown, reward chance, animation/action integrity, item consumption or validation.
- Features that would weaken account security, such as fixed CAPTCHA autofill or Beta random accounts, must be explicitly disabled in production by default.
- Do not copy a vendor's SQL architecture such as `MaxiGuard_User`, `_BridgeCommands`, `_GameServerCommands`, `_Ref*` tables or procedure names into OpenVSRO. Use the existing vSRO SQL naming/schema conventions established by the `.bak` forensic audit.
- Do not add a dedicated SQL trigger for every feature automatically. Reuse verified native objects and create DB objects only when the per-feature Database Impact Record proves they are required.
- Avoid synchronous database calls from GameServer/world ticks. Use bounded async queues or the project's existing job/service architecture with ownership/thread rules.
- Distinguish features supported by public vendor claims from features proven in OpenVSRO. Paid-filter parity is a feature discovery baseline, not a claim of identical implementation or commercial equivalence.

## 3.9 Research source register

Primary vendor sources:

1. VSROPlus — https://vsroplus.com/features
2. VSROPlus Help Center — https://vsroplus.com/helpcenter/features
3. MaxiGuard showcase — https://www.maxiguard.org/docs-site/?lang=en
4. MaxiGuard full feature list — https://www.maxiguard.org/docs-site/index.php?lang=en&page=features
5. MaxiGuard architecture — https://www.maxiguard.org/docs-site/index.php?lang=en&page=handbook%2Farchitecture
6. MaxiGuard SQL integration — https://www.maxiguard.org/docs-site/index.php?lang=en&page=handbook%2Fsql-basics
7. MaxiGuard triggers — https://www.maxiguard.org/docs-site/index.php?page=triggers%2Foverview
8. KGuardEDGE English — https://guide.kguardedge.com/english
9. KGuardEDGE Turkish — https://guide.kguardedge.com/turkish

Public commercial listings / release histories:

10. vSroMax Filter (vSRO 1.188 monthly rental) — https://sroway.com/threads/vsromax-filter-protection-management-events-and-custom-systems-vsro-1-188.1334/
11. VSROMAX V2/V4.x public release/history — https://silkroadlobby.com/threads/release-vsromax-v2-the-future-of-vsro188-new-gui-item-linking-new-party-more.31254/
12. F8Filter historical paid product — https://www.vsro.org/konular/f8filter-vsro-exploit-ve-ddos-koruma-yontemleri.6254/
13. TGuard current vSRO advertisement — https://srocave.com/konular/sunucunuz-bizler-ile-guvende-silkroad-sunucunuz-icin-zirve-guvenlik-t-guard-vsro-ile-tanisin.3759/

Historical/community sources, not current paid-product proof:

14. WFilter historical Premium offer — https://silkroadlobby.com/threads/release-wfilter-vsro-packet-filter.30677/
15. WFilter full-source release announcement — https://www.vsro.org/konular/release-wfilter-full-source-code-release.18916/
16. NaviFilter historical Premium release — https://www.elitepvpers.com/forum/sro-pserver-guides-releases/4246486-release-navifilter-advanced-packet-filter.html
17. NaviFilter cracked/leaked community repost — https://www.vsro.org/konular/release-crack-navifilter-free-premium-features-included.17248/
18. Z-Filter Beta/community reference — https://silkroadlobby.com/threads/release-z-filter-packet-filter-vsro-files-anti-exploit-beta.31275/
19. Community filter index including STFilter/TGuard — https://www.oyunforums.com/bolum/vsro-guard-bilgi-sistemler.219/
20. Vanguard-R category points to iSRO-R, not verified vSRO — https://srotop.com/

---

# PART 4 — PAID-FILTER RESEARCH COMPLETION GATE

The public research pass is sufficient to seed the additive candidate catalog, but it is not proof that every possible paid/private vSRO filter has been identified. Before implementation, the Agent must run a fresh vendor/source verification pass and update the source register with:

- Vendor/product name and exact version/build.
- Whether the product is current, historical, discontinued, beta, free, cracked/leaked or unknown.
- Supported server file version(s), specifically whether vSRO 1.188 is explicitly supported.
- License model (monthly, one-time, capacity-based, free, paid add-on or unknown).
- Official feature page, public sales page and update/changelog date.
- Feature catalog with evidence per feature.
- Which features require client executable changes, Media.pk2 files, GameServer/ShardManager changes, Gateway/Agent/Download protection, SQL objects or external services.
- Whether the feature claim is a vendor statement, user report, third-party summary or tested source behavior.
- Any licensing/security warning, including cracked binaries or unknown original authors.

## 4.1 Products that should be rechecked during future research

- VSROPlus.
- MaxiGuard.
- KGuardEDGE.
- vSroMax Filter.
- VSROMAX V2/V4.x Premium package.
- F8Filter (historical status requires confirmation).
- TGuard (technical catalogue needed).
- WFilter (historical Premium, later free source release).
- NaviFilter (historical Premium, public leaked/cracked repost; never use the crack).
- Z-Filter and STFilter (community/free references, not current paid proof).
- Vanguard-R/VanguardR: verify only if a direct vSRO-specific vendor page is found; do not substitute iSRO-R references.

## 4.2 Final rule

The purpose is not to recreate a particular commercial filter internally. The purpose is to build an original, native OpenVSRO platform that covers the useful, evidenced gameplay, security, client, live management, event, economy and developer capabilities identified in this research—while preserving vSRO 1.188 behavior, the existing DB style, the original client architecture, the user's CPM architecture, and the existing AI-first implementation priorities.

---

# PART 5 — OASISBOT / RSBot GAMEPLAY & NAVIGATION REFERENCE EXTRACTION

## 5.1 Purpose and authority

The Agent must inspect the public OasisBot repository as an **external behavioral and algorithmic reference** for OpenVSRO vSRO 1.188. Its purpose is to accelerate feature discovery, behavioral specification, navigation research, and test-case design. It is not a runtime dependency, a replacement GameServer, or an implementation template to transplant wholesale.

Primary source: https://github.com/Silkroad-Developer-Community/OasisBot

Useful source areas to inspect (verify actual paths against the checked-out commit; do not assume these paths or APIs are unchanged):

- `Botbases/RSBot.Training/` — training behavior and bundled combat/protection/targeting logic.
- `Library/RSBot.NavMeshApi/` — NavMesh, terrain, region, collision and navigation data handling.
- `Library/RSBot.Core/` — shared player, entity, skill, item, inventory, reference, network and client abstractions.
- `Library/RSBot.Loader.Library/` and any native loader projects — client integration mechanisms; inspect for exclusion and architecture understanding only.
- Plugin, UI, event, quest, party, trade, alchemy, pet and statistics projects — feature discovery and behavior references where present.

The Agent must record the exact repository commit SHA, branch/tag, file paths, symbols, and line ranges used for every extracted behavior. Re-check the current repository and its license before relying on any previous analysis. The repository's published license has been identified as GNU AGPL v3; confirm the checked-out LICENSE and seek legal review before copying, adapting, linking, or distributing any code. **Default policy: clean-room reimplementation from documented behavior, no copied OasisBot source.**

OasisBot's advertised version support includes vSRO 1.188, but this does not prove that every module, reference parser, movement rule, packet, or behavior is compatible with the exact OpenVSRO checkout. The authoritative target remains this project's vSRO 1.188 source, actual SQL backups, and actual PK2 archives.

## 5.2 Mandatory extraction workflow — audit before implementation

Do not begin implementation merely because a feature or class name exists in OasisBot. Complete these steps first:

1. Clone or otherwise inspect the repository read-only. Record commit SHA, license, project/solution layout, target frameworks, native dependencies, and build requirements.
2. Inventory every project and classify it as gameplay behavior, navigation/data parser, protocol/client integration, UI, plugin/example, utility, test, or unrelated infrastructure.
3. Trace each candidate feature from entry point through state, decisions, conditions, timers, configuration, data access, and side effects. Record important edge cases and failure paths.
4. Separate actual implemented behavior from TODOs, stubs, examples, UI-only options, untested assumptions, and features that require an active client/proxy.
5. Create an OasisBot Feature Extraction Register. Each entry must contain: `ReferenceFeatureID`, feature name, repository path/symbol, commit SHA, observed behavior, configuration/options, preconditions, state transitions, algorithm summary, inputs/outputs, dependencies, limitations, license/copyright status, OpenVSRO mapping, and test ideas.
6. Map every candidate against the existing Master Feature Catalog (including all current domains and the paid-filter additions). Reuse an existing Feature ID where the capability is already catalogued; add a new feature only when it is genuinely distinct. Do not delete, rename, renumber, or weaken existing Master requirements.
7. Verify each mapped behavior against OpenVSRO's own C++ source, the actual vSRO 1.188 SQL `.bak` objects, and the actual PK2/media data. Record disagreements rather than silently adopting OasisBot assumptions.
8. Produce a gap and dependency report before coding: already supported natively, incomplete, broken, missing, incompatible, client-only, proxy-only, or not applicable.
9. Only after the audit and architecture review may the Agent implement an original server-native equivalent.

The output of this phase must include:

- `OasisBot_Repository_Inventory.md`
- `OasisBot_Feature_Extraction_Register.md`
- `OasisBot_to_OpenVSRO_Feature_Mapping.md`
- `OasisBot_Navigation_and_NavMesh_Study.md`
- `OasisBot_Exclusion_and_License_Report.md`
- Updated existing Feature Catalog and Dependency Matrix entries (additive edits only).

If the repository is not present locally, obtain it from the public URL only when network access and policy permit. Do not fabricate source paths, class names, behavior, or test results. Mark anything not inspected as `NOT_VERIFIED`.

## 5.3 What to extract and use as reference

### A. Combat decision-making and target selection

Study training/combat modules for behavioral rules, not their packet execution. Extract and document:

- Target eligibility: alive/dead, attackable, in range, region/area, line-of-sight or reachability, ownership, party context, and target validity.
- Target priority: hostile target attacking the character, threat/danger, distance, target type, configured preferences, and stable tie-breaking.
- Target switching rules, target stickiness, interruption rules, invalid-target handling, and temporary blacklist/failed-path behavior.
- Skill selection and rotation: weapon/skill compatibility, mastery requirements, range, cooldown, MP/SP/resource requirements, status requirements, imbue, buffs, attack skills, and fallback behavior.
- Combat state machine: idle, acquire, approach, engage, recover, reposition, disengage, dead, and recovery/resurrection states as supported by source evidence.
- Emergency decisions: health/mana thresholds, bad-status recovery, pills, potion cooldowns, death handling, and safe disengagement.
- Monster avoidance, preferred/forbidden targets, lure behavior, and aggro/threat handling.

**OpenVSRO implementation rule:** the AI controller must call the same authoritative GameServer combat, skill, cooldown, status, damage, aggro, death and item-consumption services used by human characters. Never send attack/skill packets from an emulated client, call packet handlers as a substitute for gameplay services, or directly mutate HP/MP/damage/cooldowns in SQL.

### B. Navigation, NavMesh and movement research

Study `RSBot.NavMeshApi` and navigation-related code for:

- NavMesh file/container parsing and version assumptions.
- Terrain, region, dungeon, cell, height, edge, object and linkage representations.
- Collision queries, raycasts, walkability, height resolution, region boundaries and blocked passages.
- Graph construction, A* or other pathfinding, heuristic/cost calculation, priority queues, route smoothing, waypoint/link transitions and teleport links.
- Dynamic obstacles or moving entities, unreachable destinations, partial paths, path invalidation, retries and stuck detection where implemented.
- Coordinate transforms, region/world coordinate conversions, movement bounds and precision.
- Differences between walking, running, teleporting, dungeon transitions and other travel mechanisms.

**Critical distinction:** OasisBot may compute paths and then execute movement through a client/proxy movement flow or generate route scripts. OpenVSRO must not adopt that execution model. Reuse only independently verified data-format knowledge and algorithmic concepts. Implement a server-authoritative navigation/path-following service that produces legal world movement through the native GameServer movement pipeline, including collision, speed, region transition, teleport validation and anti-cheat invariants.

Do not assume an OasisBot NavMesh parser can read every OpenVSRO map or archive. Validate against actual vSRO 1.188 NavMesh/map assets from this repository and PK2 files. Build parser fixtures and compare coordinates, cell IDs, heights, region transitions and raycast results with known in-game locations.

### C. PK2 and reference-data parsing

Inspect reference manager/parser and PK2 reader code for file-format knowledge and reference-data relationships, including (where actually present):

- `RefObjCommon`, `RefObjChar`, `RefObjItem` and related object definitions.
- `RefSkill`, mastery/skill requirements and skill text data.
- `RefQuest`, quest conditions, objectives and rewards.
- `RefTeleport`, teleport links and destinations.
- `RefShop`, shop inventory and service references.
- `RefText`, localization/text mapping and code-name resolution.
- Level, item, monster, pet, NPC and alchemy-related reference records.

Use these as a secondary parser/reference implementation to help understand the format. Compare every extracted ID, code name, field, relationship and version assumption against the actual OpenVSRO PK2 archives and the actual SQL `.bak` data. Record archive path and internal PK2 path for each asset. Do not invent missing records or treat OasisBot's bundled assumptions as canonical.

Do not copy OasisBot-owned assets, icons, UI resources, media files, proprietary data, or third-party assets into OpenVSRO. No PK2 repacking or client modification is authorized merely because OasisBot can parse an archive. Any OpenVSRO PK2 change must independently pass the project's existing asset audit, provenance, compatibility and packaging requirements.

### D. Loot, inventory, items and pets

Extract rules where present for:

- Loot eligibility and ownership, item filters, rarity/quality preferences, pickup range, pickup retry and expiration handling.
- Inventory capacity, item stacking, blocked slots, item classification and pickup priority.
- Pet pickup behavior, pet inventory, pet commands and ownership constraints.
- Item-use conditions, potion/pill use, equipment/weapon switching and resource constraints.

Implement through authoritative GameServer item, inventory, pickup, ownership, pet and transaction services. Do not grant items or gold by direct SQL updates or bypass drop ownership, capacity, pickup range, item creation and audit rules.

### E. Party, quest, job/trade, alchemy and progression feature discovery

Inspect available modules for behavior and configuration. Candidate capabilities include:

- Party invitation/acceptance, party matching, leader/follower roles, member selection, party buffs, role-aware target choices, formation/follow behavior and member-loss recovery.
- Quest acceptance, prerequisites, objectives, kill/collect/interact steps, item requirements, turn-in, reward choice and repeatability.
- Job/trade route selection, transport selection, goods purchase/sale, danger assessment, escort/ambush response, delivery and reward settlement.
- Alchemy option selection, material requirements, enhancement attempts, item protection, success/failure outcomes and resource budgeting.
- Leveling/progression statistics, EXP/hour, kills/hour, gold/hour and session summaries.
- Pet/companion/mercenary features only where the source actually implements them; do not infer full systems from a menu label.

OasisBot automation of these systems is a behavioral reference, not permission to automate OpenVSRO through a client. All resulting OpenVSRO behavior must execute through the existing native GameServer systems and transaction rules. If a referenced capability is absent or only a UI placeholder, record it as absent/partial rather than claiming it is implemented.

### F. Configuration and observability

Extract useful configuration concepts, default values, validation rules, per-character/per-profile scopes, statistics and event logging where they are genuinely implemented. Map these to OpenVSRO's existing configuration model and standalone `OpenVSRO.ControlPanel.exe` only after the backend capability is implemented.

The Control Panel is for configuration, administration, monitoring and audit. It is not the AI runtime. Closing it must not stop AI characters, offline hunting, navigation, scheduler work or world simulation.

## 5.4 Explicitly forbidden: do not take or integrate these OasisBot mechanisms

The Agent must not copy, link, embed, port, execute, or introduce the following into OpenVSRO runtime or build dependencies:

1. **Network proxy architecture:** proxy listeners, fake servers/sessions, client-to-proxy-to-server forwarding, Gateway/Agent/Download interception, packet forwarding, or proxy-based filtering.
2. **Clientless login / retained Agent sessions:** ClientlessManager, fake login, keepalive-based online persistence, or any design that keeps a character alive through a separate AgentServer socket after the game client closes. This is not server-native offline AI.
3. **External bot client execution:** a second client, headless client, client emulator, clientless session, or remote bot process that logs into the normal game services to play a character.
4. **Packet-driven AI control:** sending movement, attack, skill, pickup, item-use, party, quest or trade packets as if the AI were a player client. Do not use packet handlers as the AI's internal gameplay API.
5. **DLL injection, hooks and detours:** loader DLLs, Detours, injected modules, process memory reads/writes, API interception, window/message hooks, graphics hooks, overlays, or client process manipulation.
6. **External automation and route scripts:** generated `.rbs` or similar scripts that replay client movement, mouse/keyboard automation, pixel/image recognition or client UI automation as the AI execution mechanism.
7. **WinForms/SDUI as the target UI:** do not replace the original Silkroad client UI or the standalone OpenVSRO Control Panel with OasisBot's desktop UI. Do not copy its visual assets.
8. **Direct database gameplay mutation:** do not use SQL updates as a shortcut to move characters, kill mobs, award EXP/gold/items, complete quests, apply skills, alter cooldowns or settle jobs.
9. **Unverified or unsafe behavior:** do not import anti-detection, evasion, account manipulation, CAPTCHA bypass, client identity spoofing, or behavior whose purpose is to conceal an external bot.

OasisBot networking and client integration may be inspected only to understand protocol boundaries and to document why those mechanisms are excluded. No runtime dependency or source-code transplant is permitted under this specification.

## 5.5 Native OpenVSRO architecture mapping

For each accepted feature, the Agent must map the reference behavior into the existing architecture before implementation:

| Reference capability | Required OpenVSRO owner | Required native integration |
|---|---|---|
| Combat/targeting/skills | Native AI Character Runtime + GameServer combat services | Native target/skill decision APIs; same validation as human characters |
| Protection/recovery | AI survival/decision services + GameServer item/status services | Real cooldown, status, consumption and death rules |
| NavMesh parsing | Offline asset/data tooling or approved server data loader | Verified parser and versioned data model |
| Pathfinding/path following | GameServer world/navigation subsystem | Authoritative movement, collision, speed and transition validation |
| Loot/inventory/pets | AI behavior + GameServer item/pet/inventory services | Native ownership, capacity, pickup and transaction paths |
| Party | AI party coordinator + native party service | Existing invitation, membership, role and party rules |
| Quest | AI progression planner + native quest service | Existing prerequisites, objectives, item checks and rewards |
| Job/trade | AI job planner + native job/trade services | Existing goods, transport, risk, delivery and settlement rules |
| Alchemy | AI decision layer + native alchemy service | Existing material, chance, protection and result handling |
| Statistics | Server telemetry/analytics | Server-authoritative events and persisted aggregates |
| Admin configuration | OpenVSRO.ControlPanel.exe | Authenticated, permissioned, audited management API; no runtime dependency on UI |

The mapping must identify exact source files/classes/functions, thread ownership, tick/update model, synchronization rules, SQL dependencies and PK2 dependencies. If no appropriate native service exists, create a design proposal and tests first; do not create a parallel fake gameplay implementation.

## 5.6 Required AI implementation order and offline behavior

This research must respect the project's existing AI-first order. Do not reorder the Master plan:

1. Native AI Character Runtime and actor lifecycle.
2. Native world representation, navigation data loading, pathfinding and authoritative path following.
3. Combat state machine, target selection, threat/avoidance, skill decisions and survival/protection.
4. Loot, inventory and progression through native services.
5. Offline AutoBot / persistent AI control after the core actor runtime is proven.
6. Party coordination, companions/mercenaries/pets where supported, quests, jobs/trade, alchemy, economy and advanced behaviors.
7. Native original-client UI integration and Control Panel management/observability.

An offline AI character is a server-owned actor with an explicit controller state and lifecycle. It is not an online socket kept alive without a client. The server must persist authoritative state and safely hand control between a human client and AI controller. Reconnection must restore the actual server state without duplicate actors, duplicate rewards, duplicated inventory operations or conflicting controllers. Human↔AI handover must be atomic or otherwise protected against concurrent command execution.

The AI must obey the same world simulation, combat, movement, cooldown, item, inventory, death, resurrection, quest, party, job and economy rules as a human-controlled character. Server-side AI identity must be explicit for administration and policy; it must not be used to bypass gameplay validation.

## 5.7 Required test plan

For each extracted and implemented feature, add reproducible tests. At minimum:

- Targeting: nearest valid target, threat-priority target, invalid/dead target, unreachable target, target switch, blacklist expiry, region boundary.
- Combat: skill cooldown, range, weapon/mastery requirements, insufficient MP/SP, buff expiry, status effects, interrupted combat, death and recovery.
- Navigation: valid path, no path, blocked corridor, collision/raycast, height change, region/dungeon transition, teleport link, dynamic obstruction, stuck recovery and path recalculation.
- Loot: ownership, competing pickup, inventory full, stack behavior, item expiration, pet pickup and duplicate pickup prevention.
- Party/quest/job/alchemy: prerequisite failures, concurrent requests, disconnect/handover, duplicate reward prevention, invalid items, transaction rollback and server restart recovery.
- Offline lifecycle: client disconnect, AI continues, server restart/recovery as designed, client reconnect, atomic controller handover, no duplicate actor, no duplicate progress/rewards and consistent persisted state.
- Regression: compare human and AI outcomes for the same native action conditions; ensure AI cannot exceed the human gameplay rules.

Tests must run against isolated development worlds/databases and controlled fixtures. Do not use production accounts or live production databases for experiments. Record test data, expected/actual outcomes, logs and commit IDs.

## 5.8 Feature status and evidence labels

Every OasisBot-derived candidate must be marked with one of these statuses:

- `OASISBOT_SOURCE_VERIFIED` — inspected in the exact recorded commit and behavior traced.
- `OASISBOT_PARTIAL_OR_LIMITED` — only partial implementation or limited conditions found.
- `OASISBOT_UI_ONLY_OR_UNPROVEN` — option/menu/claim exists but operational behavior was not proven.
- `OASISBOT_NOT_FOUND` — not found after a documented repository search.
- `OPENVSRO_NATIVE_EXISTING_AND_VERIFIED` — independently verified in OpenVSRO source/runtime.
- `OPENVSRO_NATIVE_INCOMPLETE` — native implementation exists but is incomplete.
- `OPENVSRO_NEW_NATIVE_FEATURE` — genuinely missing and approved for native implementation.
- `INCOMPATIBLE_OR_EXCLUDED` — proxy/client/loader/clientless design or otherwise conflicts with project rules.
- `LICENSE_REVIEW_REQUIRED` — copying, adaptation or derivative use has not been legally cleared.

Never translate `OASISBOT_SOURCE_VERIFIED` into `OPENVSRO_NATIVE_EXISTING_AND_VERIFIED`. Evidence from the reference project and evidence from OpenVSRO must remain separate.

## 5.9 OasisBot source register

- Repository: https://github.com/Silkroad-Developer-Community/OasisBot
- README: https://github.com/Silkroad-Developer-Community/OasisBot/blob/main/README.md
- NavMesh API directory (verify current tree): https://github.com/Silkroad-Developer-Community/OasisBot/tree/main/Library/RSBot.NavMeshApi
- Training botbase directory (verify current tree): https://github.com/Silkroad-Developer-Community/OasisBot/tree/main/Botbases/RSBot.Training
- Core library directory (verify current tree): https://github.com/Silkroad-Developer-Community/OasisBot/tree/main/Library/RSBot.Core
- License: https://github.com/Silkroad-Developer-Community/OasisBot/blob/main/LICENSE

These URLs are discovery entry points, not proof that every listed file or feature exists in every branch/commit. The Agent must capture exact source evidence from the checkout used.

## 5.10 Final acceptance gate

The OasisBot research is complete only when the Agent has delivered the repository inventory, extraction register, feature mapping, navigation study, exclusion/license report, and additive updates to the existing Master Feature Catalog and Dependency Matrix. No code may be copied or runtime integration started before the license and architecture gates are passed.

The final objective is to use OasisBot to reduce discovery and design effort while producing an original, server-authoritative OpenVSRO vSRO 1.188 implementation. Preserve all existing Master requirements, paid-filter research, native-client constraints, database/PK2 audit requirements, and AI-first delivery order. Add this research as an additive reference domain; do not remove or replace existing content.

---

# PART 6 — SILKROAD NATIVE DOCUMENTATION & REVERSE-ENGINEERING REFERENCES

**Target project:** OpenVSRO / Silkroad Online vSRO 1.188  
**Purpose:** Use the SilkroadDoc Wiki and ferdoran/silkroad-docs as technical discovery references for native protocol, packet structures, server architecture, game objects, asset formats, world/navigation systems and feature dependency analysis.  
**Architecture rule:** These repositories are documentation and research references only. They do not authorize importing a proxy, packet-filter runtime, injected client component, fake session, external bot, or alternate server architecture into OpenVSRO.

## 6.1 Reference repositories and authority

### A. DummkopfOfHachtenduden / SilkroadDoc Wiki

- Repository landing page: https://github.com/DummkopfOfHachtenduden/SilkroadDoc
- Wiki: https://github.com/DummkopfOfHachtenduden/SilkroadDoc/wiki
- Wiki clone/discovery URL: https://github.com/DummkopfOfHachtenduden/SilkroadDoc.wiki.git

The repository README indicates that the documentation was moved to the GitHub Wiki and that its packet/file-format analysis is based on vSRO 1.188. This makes it a particularly relevant version-specific reference for the OpenVSRO target. The base repository is archived; the Agent must inspect the wiki itself and record the exact revision or last-updated state available at audit time.

Use the Wiki to investigate, where documented:

- Packet/opcode definitions, packet direction, field order, field widths, optional fields, arrays, conditional fields and serialization details.
- Client/server message flows and the conditions under which messages are sent or accepted.
- Silkroad client data structures and file formats.
- PK2 container structure, resource organization and relevant media/data file formats.
- Reference data structures and relationships between client resources and server-side game entities.
- Movement, world, region, object and navigation-related formats where the Wiki provides evidence.

Do not assume that every page is complete, current, internally consistent or applicable to the exact OpenVSRO source revision. Capture the page title, exact URL, revision/date if available, relevant section, extracted structure and confidence level. If a page only names an opcode without documenting its payload or state conditions, record it as a lead—not as a complete packet specification.

### B. ferdoran / silkroad-docs

- Repository: https://github.com/ferdoran/silkroad-docs
- Documentation tree: https://github.com/ferdoran/silkroad-docs/tree/main/docs
- Server binary analysis: https://github.com/ferdoran/silkroad-docs/blob/main/docs/server_binary_analysis.md

This repository is a broader reverse-engineering documentation collection. One inspected document, `docs/server_binary_analysis.md`, describes analysis of `SR_GameServer_Andreas.exe` and `AgentServer.exe`, cross-referenced with client-side documentation. It reports a server opcode-dispatch table, hot-path handlers, object/interface hierarchies, recovered stored-procedure references, server framework classes, gameplay object classes, event-handler classes and state enumerations.

The inspected document describes, among other items:

- A reported dispatch table at `0xCCF110`, with 2,048 entries of 8 bytes and indexing described as `opcode & 0x7FF`.
- Reported hot-path packet handlers and a larger set of `IGObj` interface methods.
- A reported set of recovered stored-procedure references.
- Object families including `IGObj`, `CGObj`, `CGObjStruct`, `CGObjMobile`, `CGObjMover`, `CGObjChar`, `CGObjPC`, `CGObjMob`, `CGObjNPC`, `CGObjEventZone` and `CGObjCOS` variants.
- Character-associated managers such as `COSManager`, `QuestManager` and `SpotManager`.
- Server framework concepts such as `CServerProcessMain`, `CServerProcessOverlap`, `CServerApp`, `CSession`, `CCmdDispatcher`, `CGObjFactory`, `CGame`, `CGameAI` and `CEventHandler`.
- Event-handler references for systems such as Fortress of Roc, Battle Arena and Flag World.
- State/enumeration concepts including life, motion, body mode, battle, PvP and message-processing states.
- Example opcode references for movement, chat, inventory movement, storage, entity selection, NPC interaction, item use and character stat requests.

**Critical compatibility warning:** The inspected binary-analysis document names specific analysed binaries, including `SR_GameServer_Andreas.exe`, `AgentServer.exe` and a separately identified client build. Its addresses, offsets, dispatch-table layout, class names, vtables, enum values, packet handlers and stored-procedure names are not automatically facts about the OpenVSRO checkout. They must be independently verified against the actual vSRO 1.188 source, exact binaries, symbols/disassembly where appropriate, SQL `.bak` contents and runtime traces. Never hard-code a reported address or binary layout into OpenVSRO solely because it appears in this reference.

The Agent may inspect additional documents in this repository (messages, protocol, assets, PK2, terrain, navigation and gameplay systems), but must first verify that each exact path exists in the checked-out tree. Do not infer that a guessed filename or linked path exists. Record inaccessible, missing or unverified documents explicitly.

## 6.2 Mandatory repository audit workflow

Before using either reference to make an implementation decision, the Agent must:

1. Record repository URL, branch, commit/revision or wiki revision, retrieval date and license/usage notices where present.
2. Inventory the actual Wiki pages and repository documentation files. Save an index of page/file title, exact URL/path, subject, version claim and inspection status.
3. Separate direct documentation statements, observed source/binary evidence, author interpretation, community claims and the Agent's own inference.
4. Extract exact packet structures only when the source documents enough information to do so. Record opcode, direction, payload fields, types, sizes, optional/conditional behavior, sequence/state prerequisites, response behavior and confidence.
5. Extract server architecture claims with the exact evidence location. Distinguish conceptual class names from confirmed OpenVSRO classes and distinguish recovered binary symbols from source-level APIs.
6. Inspect all relevant documentation for PK2/media formats, reference data, terrain, navigation, collision, regions and world objects. Record parser requirements and unknowns; do not fabricate missing format details.
7. Cross-check each candidate against OpenVSRO's actual C++ source and current build, the actual vSRO 1.188 SQL Server backups, the original client source and the actual PK2 archives.
8. Resolve conflicts in favor of reproducible evidence from the exact OpenVSRO target build. Preserve conflicting reference claims in the evidence log rather than silently choosing one.
9. Add accepted findings to the existing Master Packet Registry, Server Architecture Map, PK2/Asset Catalog, World/Navigation Data Map, Feature Catalog and Dependency Matrix. Reuse existing Feature IDs where the capability is already catalogued; do not duplicate or renumber existing requirements.
10. Complete the gap/dependency assessment before implementation. A documentation page or reverse-engineering claim alone is never proof that a feature is implemented in OpenVSRO.

## 6.3 Master Packet Registry requirements

Create or update one authoritative packet registry. Every packet entry must contain, where evidence exists:

- `PacketID` and opcode (hexadecimal and decimal where useful).
- Name/purpose and owning subsystem.
- Direction: client-to-server, server-to-client, service-to-service, or unknown.
- Source reference: exact Wiki page/document, exact OpenVSRO source file and symbol, and any runtime trace/test.
- Payload schema in wire order, including field type, width, signedness, encoding, array/list rules and optional fields.
- Security/encryption/handshake context where relevant; do not assume all packets share one state or security mode.
- Required connection, character, world or gameplay state before acceptance.
- Server validation and authoritative side effects.
- Response packet(s), error/rejection behavior and relevant state transitions.
- Related SQL tables, stored procedures, triggers or transactions, if any.
- Related PK2/media/client resources, if any.
- Version evidence and confidence label.
- Test vectors: valid payload, boundary values, malformed payload, invalid state, replay/duplicate request and expected response.

Use explicit statuses such as `DOCUMENTED_REFERENCE_ONLY`, `OPENVSRO_SOURCE_CONFIRMED`, `RUNTIME_CONFIRMED`, `PARTIALLY_VERIFIED`, `CONFLICTING_EVIDENCE` and `UNKNOWN`. A packet must not be marked source- or runtime-confirmed from a Wiki entry alone.

## 6.4 Server architecture and gameplay object map

Use ferdoran's server binary analysis as a discovery map for concepts worth searching for in the OpenVSRO source. In particular, investigate the native ownership and lifecycle of:

- Base game objects and world objects.
- Static structures, mobile movers, characters, monsters, NPCs, event zones and COS/pet/mercenary categories.
- Player-character-owned managers for quests, COS/pets, spots or comparable gameplay state.
- Session, command-dispatch, server-process, game-world, object-factory and event-handler responsibilities.
- Life/motion/body/battle/PvP/message-processing state machines.
- Fortress, Battle Arena, Flag World and other event implementations actually present in the target source/database.

For every concept, record:

`ReferenceConcept | ReferenceEvidence | OpenVSROSourceMatch | ActualOwner | Lifecycle | StateModel | Thread/TickOwner | DBDependencies | PacketDependencies | PK2Dependencies | Status | Tests`

Do not introduce parallel classes merely to imitate names in a reverse-engineered document. Prefer existing OpenVSRO ownership and lifecycle. If the source has a materially different design, document the difference and design against the real source.

### Native AI Character Runtime cross-check

The reference material may help discover character, mover, AI, COS, event and state concepts, but it does not change the existing AI-first requirements:

1. AI-controlled characters must be native server-owned gameplay actors.
2. AI must call the same authoritative movement, combat, skill, inventory, loot, quest, party and persistence services used by human-controlled characters.
3. Offline AutoBot must not depend on a fake client, proxy session, clientless login, packet injection or an always-open player socket.
4. Human-client disconnect, AI takeover, reconnect and controller handover must have explicit lifecycle/state transitions and concurrency protection.
5. Never use direct SQL edits to simulate gameplay progression or bypass native validation.

## 6.5 PK2, Media and client-resource investigation

Use the documentation as a guide to identify formats and likely resource families, then verify them against the actual project archives. The Agent must inspect the real PK2 files and produce an inventory of:

- Archive identity, version/build, file count, directory structure and duplicate/conflicting paths.
- Internal resource path, file type, size/hash and parser/decoder status.
- Media/text/reference resources and their relationship to RefObj/skill/item/quest/teleport or other game data.
- UI windows, controls, icons, textures, fonts, strings and layout resources required by approved native in-game features.
- Map, region, terrain, navigation, collision and world-object resources where present.
- Existing resources that can be reused, resources that need a native client change, and genuinely missing resources.

Maintain a cross-layer asset mapping:

`FeatureID | ClientFeature | PK2Archive | InternalPath | ResourceType | ExistingOrMissing | ClientCodeOwner | Text/StringIDs | ServerDependency | DBDependency | ValidationEvidence | Status`

Do not assume a feature needs a new PK2 resource just because it has a UI description. Conversely, do not claim a native client feature is complete until the actual client code, required resource paths, text IDs and runtime behavior have been checked. Never replace the original Silkroad client UI with an overlay, injected framework or separate external window.

## 6.6 Database and stored-procedure cross-validation

Reverse-engineering references may point to stored procedures or database behavior, but the actual SQL Server `.bak` files remain authoritative for the user's database build. For each referenced database object:

1. Locate the exact object in the restored isolated backup and record database/schema/object name.
2. Extract the complete definition and parameters for stored procedures, functions, views and triggers where available.
3. Identify tables read/written, keys, constraints, transaction boundaries, side effects and callers.
4. Compare the reference name/behavior with the actual object; record renamed, missing, changed or version-specific objects.
5. Trace the corresponding OpenVSRO C++ call site and runtime behavior.
6. Never create a replacement procedure, trigger or table based only on a recovered name or a reverse-engineering note.
7. Keep all discovery and experiments isolated from live/production databases; use additive, reversible migrations only after explicit design and review.

A reference claiming that a procedure was recovered is not proof that the same procedure exists in the user's `.bak`, has the same signature, or is called by the current OpenVSRO source.

## 6.7 Required cross-layer dependency matrix

Update the existing Master Dependency Matrix with the following minimum fields for every affected feature:

`FeatureID | FeatureName | WikiEvidence | ReverseEngineeringEvidence | EvidenceConfidence | OpenVSROServerFiles | ServerSubsystem | PacketIDs | DatabaseObjects | DBImpact | ClientSourceFiles | PK2ArchivePaths | ResourceImpact | CMPModule | NativeGameUI | Dependencies | TestCases | ImplementationStatus`

The matrix must identify whether each requirement needs:

- GameServer/ShardManager/Agent/Gateway/Download or another actual native service.
- A new or existing packet and corresponding client/server handling.
- SQL tables, columns, indexes, constraints, stored procedures, triggers or jobs.
- Original `sro_client` source changes.
- Existing or new Media.pk2/other PK2 resources.
- `OpenVSRO.ControlPanel.exe` CMP management/monitoring screens.
- Native in-game player or GM UI.
- Scheduler, event, analytics, permissions, audit logging or recovery support.

Do not mark an entire feature complete because one layer exists. Track each layer independently and require end-to-end acceptance evidence for the final feature status.

## 6.8 Evidence and confidence policy

Use the following labels consistently:

- `V188_DOCUMENTED_REFERENCE` — explicitly documented as vSRO 1.188 in the reference, but not yet checked against OpenVSRO.
- `REFERENCE_VERSION_UNCLEAR` — documentation does not establish the exact client/server version.
- `BINARY_BUILD_SPECIFIC` — finding is tied to a named analysed executable/build and may not transfer to OpenVSRO.
- `OPENVSRO_SOURCE_CONFIRMED` — located and traced in the exact OpenVSRO source revision.
- `OPENVSRO_RUNTIME_CONFIRMED` — reproduced in the target runtime with recorded test evidence.
- `DB_BACKUP_CONFIRMED` — independently verified in the actual isolated SQL backup.
- `PK2_ARCHIVE_CONFIRMED` — independently verified in the actual PK2 archive and internal path.
- `INFERRED` — reasoned hypothesis that still requires direct evidence.
- `CONFLICTING_EVIDENCE` — sources disagree or source and runtime behavior differ.
- `UNKNOWN_OR_NOT_FOUND` — not established after a documented search.
- `INCOMPATIBLE_OR_EXCLUDED` — conflicts with the project's native architecture or explicit owner decisions.

Never promote a reference-only or inferred claim to a confirmed OpenVSRO feature without the corresponding source, database, asset or runtime evidence.

## 6.9 Licensing, attribution and clean-room rules

Before copying or adapting any material, inspect the exact license and notices for each repository/wiki page and any referenced external work. If licensing is absent, unclear or incompatible with the intended distribution, do not copy code or substantial expressive text. Prefer recording factual behavior, protocol observations and independently written specifications, with source attribution in the internal research register. Seek legal review where needed.

The Agent must not treat reverse-engineered addresses, class layouts, binary snippets or third-party code as permission to redistribute proprietary binaries or copyrighted assets. Do not add reference repositories as runtime dependencies merely to save implementation time.

## 6.10 Required deliverables and completion gate

The documentation/reverse-engineering audit is complete only when the Agent produces and cross-links all of the following:

1. `SilkroadDoc_Wiki_Inventory.md` — actual Wiki page inventory, revision/date and inspection status.
2. `Ferdoran_Documentation_Inventory.md` — actual repository file inventory and inspected-document register.
3. `Master_Packet_Registry` — verified packet schemas and message-flow evidence, with unresolved entries clearly marked.
4. `Server_Architecture_and_Object_Map.md` — reference concepts mapped to actual OpenVSRO source ownership/lifecycle.
5. `PK2_Media_Asset_Catalog` — actual archive/internal-path inventory and feature mapping.
6. `World_Navigation_Data_Map.md` — verified region, terrain, NavMesh, collision and movement-data findings.
7. `Database_Object_Cross_Reference.md` — reference claims mapped to actual `.bak` objects and native call sites.
8. Updated Master Feature Catalog and Dependency Matrix with unique Feature IDs and explicit evidence/status.
9. A conflict, unknowns, version-compatibility and licensing report.
10. Reproducible tests for every packet or behavior promoted to source/runtime-confirmed status.

**No implementation may be justified solely by these reference documents.** After the audit gate, continue the existing implementation plan without changing its priorities: complete the source/DB/PK2 discovery, prove Native AI Character Runtime, then combat/navigation/progression, then Offline AutoBot and safe handover, followed by the remaining gameplay systems, CMP, native original-client UI and full integration tests.

## 6.11 Final source register

- SilkroadDoc base repository: https://github.com/DummkopfOfHachtenduden/SilkroadDoc
- SilkroadDoc Wiki: https://github.com/DummkopfOfHachtenduden/SilkroadDoc/wiki
- SilkroadDoc Wiki clone URL: https://github.com/DummkopfOfHachtenduden/SilkroadDoc.wiki.git
- ferdoran documentation repository: https://github.com/ferdoran/silkroad-docs
- ferdoran docs directory: https://github.com/ferdoran/silkroad-docs/tree/main/docs
- Inspected server binary analysis document: https://github.com/ferdoran/silkroad-docs/blob/main/docs/server_binary_analysis.md

The Agent must verify every additional page/path against the actual checkout before citing it as inspected. This source register is a set of discovery entry points, not a claim that every possible document or feature has been reviewed.

---

# PART 7 — NATIVE LIVE ACTION ENGINE, REAL-TIME GAME MANAGEMENT, AND SAFE RUNTIME OPERATIONS

## 7.1 Purpose and mandatory project decision

Implement a production-grade **Native Live Action Engine** as a first-class OpenVSRO subsystem. It must allow authorized administrators to manage online characters, world entities, gameplay systems, server configuration and operational state through the standalone OpenVSRO Control Panel and, where appropriate, the original native Silkroad client UI.

This is a native-source implementation for the project's authoritative target, **OpenVSRO vSRO 1.188**. The implementation must be integrated into the actual OpenVSRO GameServer and the relevant native services. It must not depend on DLL injection, process injection, memory patching, runtime detours, external proxy filters, clientless sessions, fake player sessions, or a separate replacement server stack.

The 19 actions documented by JellyBitz/vSRO-ServerAddon are a **legacy behavioral reference and compatibility inventory**, not a complete implementation specification and not a requirement to reproduce its injection architecture. Expand that baseline into a typed, versioned, permission-aware command system. Preserve useful action semantics where they match the actual source and database, but do not blindly copy numeric IDs, unsafe SQL polling, hardcoded addresses, or implementation defects.

The Control Panel must not directly edit a character's persistent SQL rows and assume the live GameServer will notice. Runtime changes must be executed by the authoritative GameServer through the same native gameplay services used by normal player actions, then persisted through the established persistence path. Direct database operations are permitted only for explicitly designed administrative data/configuration workflows that are safe outside the live gameplay state; they must never bypass ownership, runtime invariants or game-thread execution.

## 7.2 Scope and action taxonomy

Create unique Feature IDs and typed command contracts for every action below. These are required feature requirements, not claims that the current source already implements them. For each item, inspect the exact source, packet handlers, SQL objects, PK2/media resources and runtime dependencies before marking it implemented.

### 7.2.1 Player Live Actions

The Player Action domain must include:

1. Change Character Level.
2. Change STR / INT.
3. Change HP / MP, with validation against the character's actual maximum values and current state.
4. Add Skill.
5. Remove Skill.
6. Add Buff.
7. Remove Buff.
8. Add Item.
9. Remove Item.
10. Update Inventory, including slot ownership, stack limits, item instance identity and persistence.
11. Update Equipment, including equip/unequip validation, requirements, appearance and derived stats.
12. Update Gold.
13. Update Silk, only through the verified account/currency ownership and transaction rules.
14. Change Hwan / Hwan level or state, after confirming the actual v1.188 representation and rules.
15. Change Character Title.
16. Change PvP State.
17. Change Character Position, with region, coordinate, collision, zone and ownership validation.
18. Teleport to Town, using the native teleport service and valid destination data.
19. Revive Character, respecting death state, resurrection rules, cooldowns and event restrictions.
20. Kick Player.
21. Disconnect Player, with a clear distinction between a graceful character logout and a forced transport/session disconnect.
22. Freeze Character.
23. Unfreeze Character.
24. Change Character Appearance, using valid reference IDs and client-visible state synchronization.
25. Change Guild Membership.
26. Change Party Membership.

Also audit and consider the following related actions as explicit extension candidates when supported by the actual source: character name/title metadata, job state and job level, cape/PvP appearance, character visibility, summon/recall, temporary restrictions, and character-specific notices. Do not silently expand the command surface without documenting its permissions and gameplay consequences.

### 7.2.2 World Live Actions

The World Action domain must include:

1. Spawn Monster.
2. Despawn Monster.
3. Spawn Unique.
4. Spawn NPC.
5. Spawn Ground Item, with strict authorization and item/drop safety controls.
6. Spawn Event Objects.
7. Remove World Entity.
8. Change Monster HP.
9. Change Monster Level, only if the runtime safely supports modifying the relevant entity attributes.
10. Reset Monster.
11. Force Respawn.
12. Change Spawn Rate.
13. Change Monster Aggression / aggro behavior, where supported by the native AI model.
14. Start World Event.
15. Stop World Event.
16. Open Event Zone.
17. Close Event Zone.
18. Change Weather, if weather is represented and synchronized by the target runtime/client.
19. Change World Time, if a supported world-time concept exists.

Add explicit entity ownership, spawn-group identity, region/zone membership, lifecycle, visibility/interest-management notification and cleanup semantics. Spawn and despawn operations must use the native entity factory and world lifecycle; never create database-only or client-only entities. Ground items and event objects require lifetime, pickup/interaction rules, duplicate prevention and cleanup handling.

### 7.2.3 Game System Live Actions

The Game System Action domain must include:

1. Enable / Disable Alchemy.
2. Enable / Disable Job System.
3. Enable / Disable PvP.
4. Enable / Disable Guild War.
5. Enable / Disable Party Matching.
6. Enable / Disable Unique Spawns.
7. Enable / Disable Trading.
8. Enable / Disable NPC Services.
9. Enable / Disable Item Mall Services.
10. Change EXP Rate.
11. Change SP Rate.
12. Change Drop Rate.
13. Change Gold Drop Rate.
14. Change Alchemy Rate.
15. Change Event Rewards.
16. Change Level Cap.
17. Change Mastery Limits.

For every toggle, identify all server-side enforcement points and client-visible consequences. Hiding a client button or changing a UI label is not enforcement. The server must reject prohibited actions authoritatively, and any client UI update is supplementary. Distinguish global switches, per-server switches, per-world/event switches, per-account restrictions and per-character restrictions where applicable.

Rates and caps must be typed, bounded, versioned configuration values. Define whether each setting can be applied immediately, at a safe tick boundary, after draining affected activities, after a safe reload, or only after restart. Record the previous and new values and the configuration revision used by each GameServer.

### 7.2.4 Server Operations

The Server Operations domain must include:

1. Reload Game Configuration.
2. Reload Reference Data.
3. Reload Event Configuration.
4. Reload Spawn Configuration.
5. Reload Drop Tables.
6. Reload Skill Settings.
7. Broadcast Notice.
8. Broadcast System Message.
9. Graceful Shutdown.
10. Graceful Restart.
11. Save / Flush Runtime State.
12. Get Live Server Statistics.

Add operational commands for health/status, queue depth, active sessions, player/entity counts, world/zone statistics, tick duration, memory and CPU observations where available, database connectivity, persistence backlog, command failures, scheduler state and configuration revision. Metrics must be collected from real instrumentation; do not fabricate or estimate values and label them as live measurements.

Shutdown and restart must support authorization, confirmation, a configurable drain period, player notification, save/flush barriers, timeout handling, process exit status and recovery reporting. Never claim that a restart or save succeeded before the native service confirms completion.

## 7.3 Native architecture and component ownership

Implement the following logical architecture using the project's actual native source conventions and deployment topology. Names below describe responsibilities; the Agent may map them to existing classes/modules instead of creating duplicate abstractions.

**OpenVSRO Control Panel**
- Administrator authentication and session management.
- Role-based and feature-level permissions.
- Command forms, target selection, validation feedback and confirmation for dangerous actions.
- Live command status, results, history, audit records and operational dashboards.
- Configuration editing with validation, revisioning, diff/preview and apply strategy.

**Live Action API / Command Dispatcher**
- Typed command contracts and versioned schemas.
- Authentication, authorization and target-scope validation.
- Unique Command IDs, idempotency keys and correlation IDs.
- Input validation, rate limiting, concurrency limits and dangerous-action approval.
- Routing to the correct GameServer or owning runtime process.
- Durable command acceptance and result reporting.

**GameServer Command Queue**
- Queue accepted commands and route them to the authoritative process that owns the target character/entity/world partition.
- Execute mutable gameplay state changes on the correct GameServer/world/game thread or established safe synchronization point.
- Reject stale ownership, stale entity references, invalid state transitions and expired commands.
- Return structured success/failure results and relevant state/version information.

**Player Services**
- Character stats and level.
- Inventory, item instances, equipment and currencies.
- Skills, mastery and buffs.
- Teleport, position, resurrection and life state.
- Guild, party, job and PvP state.
- Session lifecycle and client synchronization.

**World Services**
- Entity factory and lifecycle.
- Monster/unique/NPC spawning and despawning.
- Ground items and event objects.
- Spawn groups, zones, regions and world ownership.
- World events, weather/time where supported.
- Visibility, observers/interest management and client notifications.

**Game Systems**
- Alchemy, job, PvP, guild war, party matching, trading, NPC and Item Mall service gates.
- Rates, caps, reward configuration and event rules.
- Shared authoritative validation so the Control Panel cannot bypass ordinary game rules.

**Server Operations**
- Configuration and reference-data lifecycle.
- Event/spawn/drop/skill reload coordination.
- Notice and system-message delivery.
- Save/flush barriers, graceful shutdown/restart and health/metrics.

**SQL Server + Runtime State**
- Existing account, shard and log databases, after exact audit of the user's actual backups and source.
- Durable command metadata, execution results and audit records using an additive schema where required.
- Existing native persistence procedures and transactions for gameplay data.
- Configuration revisions and reload status where appropriate.

Do not force all components into a new service or introduce an unnecessary microservice architecture. First map the responsibilities to the existing OpenVSRO processes and source tree. The GameServer remains authoritative for live gameplay state.

## 7.4 Command contract and lifecycle

Define a common command envelope. At minimum it must carry:

- `CommandId`: globally unique identifier.
- `IdempotencyKey`: stable key for retry-safe submission.
- `CommandType` and `SchemaVersion`.
- `RequestedByAdminId` and authenticated principal context.
- `TargetServerId` / routing scope, when applicable.
- `TargetCharacterId`, `TargetEntityId`, `TargetWorldId` or other typed target; never rely only on a display name where a stable identifier exists.
- Typed, validated parameters.
- `CreatedAt`, `ExpiresAt` and optional scheduled execution time.
- `Reason` / operator note for sensitive actions.
- `CorrelationId` and trace context.
- Approval metadata where required.

Use an explicit lifecycle such as:

`Pending → Validating → Authorized → Queued → Processing → Succeeded | Failed | Cancelled | Expired`

A command may also enter a clearly defined retry/reconciliation state when the execution outcome is unknown after a process or connection failure. Do not mark a command failed merely because the Control Panel timed out if the GameServer may already have executed it. Reconcile by CommandId/idempotency key before retrying.

Every result must contain a stable result code, human-readable summary, execution timestamp, owning server, affected entity identifiers, relevant before/after values when safe, and diagnostic correlation ID. Do not expose stack traces, secrets or sensitive internal details to ordinary administrator roles.

## 7.5 Reliability, concurrency and transaction safety

The legacy addon's simple SQL polling loop is useful evidence of the desired live-action capability, but it is not an acceptable production command transport by itself. Do not copy its weak claim semantics, per-process table suffix model, string-concatenated SQL, default credentials, fixed sleep assumptions or non-idempotent retry behavior.

Implement and test:

1. Durable command acceptance before acknowledging that a command has been queued.
2. Atomic claiming/lease semantics so multiple GameServers/workers cannot execute the same command concurrently.
3. Lease expiry and safe recovery after worker/process failure.
4. Idempotent execution for commands that may be retried.
5. Explicit at-most-once/at-least-once behavior and reconciliation for operations whose outcome cannot be made exactly-once.
6. Per-target serialization where two commands could conflict on the same character, inventory, entity or configuration key.
7. Bounded queues, backpressure, admission control and priority classes.
8. Command expiry and cancellation semantics.
9. Dead-letter/quarantine handling for poison commands.
10. Transaction boundaries and compensation rules for multi-step operations.
11. Structured error handling for SQL timeout, deadlock, connection loss, GameServer loss and invalid runtime state.
12. No arbitrary SQL execution or arbitrary raw packet sending through the administrator API.

For item/gold/silk changes, use native inventory/currency services and transaction rules. Ensure stack/slot limits, unique item IDs, capacity, ownership, logs and persistence are correct. For guild/party operations, use the native membership services and maintain all related indexes and notifications. For teleport/position changes, verify destination, region, collision and world ownership. For spawn operations, guard against entity duplication and invalid spawn definitions.

## 7.6 Authorization, approvals and audit

Implement role-based access control with permissions at action and scope level. Example permission groups include read-only monitoring, player moderation, player inventory/currency administration, world operations, event operations, gameplay configuration, reference-data reload, server lifecycle and super-administrator.

Requirements:

- Deny by default.
- Enforce authorization in the API/dispatcher and again at the execution boundary for sensitive commands.
- Support server, world, event, character and command-type scopes.
- Require explicit confirmation for destructive or high-impact commands.
- Support dual approval for configurable high-risk operations such as mass item/currency grants, global economy changes, reference-data reloads and server shutdown.
- Audit every accepted, rejected, cancelled, expired and executed command.
- Record administrator identity, role/permission decision, source session, target, parameters or a safely redacted representation, reason, timestamps, outcome and correlation ID.
- Protect audit history from ordinary modification/deletion; define retention and export behavior.
- Never store plaintext passwords, API secrets or access tokens in command/audit payloads.

## 7.7 Configuration management and safe reload classification

Every configurable feature must declare one of these execution classes:

- `LIVE_SAFE` — can be changed immediately without invalidating active runtime objects.
- `LIVE_VALIDATED` — can be changed live only after validation and at a defined safe synchronization point.
- `SAFE_RELOAD_REQUIRED` — requires an explicit reload workflow, dependency checks, staged data and atomic swap/rollback where possible.
- `RESTART_REQUIRED` — the current runtime cannot safely adopt the change; schedule a controlled restart.
- `UNSUPPORTED` — the current source/runtime does not provide a safe implementation.
- `REQUIRES_SOURCE_IMPLEMENTATION` — capability is absent and must be implemented before it can be enabled.

For each setting/reference dataset, document:

- Owning source module and runtime consumers.
- SQL/PK2/configuration source of truth.
- Dependencies and reverse dependencies.
- Validation rules and cross-reference integrity checks.
- Whether active entities cache the data.
- Whether a reload can use immutable snapshots / staged replacement / atomic pointer swap.
- What happens to existing entities and in-progress events.
- Failure behavior and rollback/recovery plan.
- Whether restart is required and why.

Reference data must not be reloaded while consumers can observe partially updated structures. Validate the entire candidate dataset before publication. If atomic replacement is not supported by the current architecture, mark the feature `RESTART_REQUIRED` rather than pretending the reload is safe.

## 7.8 Additional administrative capabilities

Implement the following supporting capabilities where they fit the existing architecture:

1. **Scheduled Actions** — schedule a command for a specific time with timezone handling, expiry, permissions revalidation and cancellation.
2. **Bulk Actions** — operate on a selected set of targets with per-target outcomes, bounded concurrency and partial-failure reporting.
3. **Action Templates** — reusable, parameterized command templates with permission checks at execution time.
4. **Conditional Actions** — trigger actions only when explicit monitored conditions are met; include safeguards against repeated triggering.
5. **Action Preview** — show the intended targets, validation findings, configuration diff and expected impact before execution.
6. **Approval Workflow** — one or more authorized reviewers approve high-risk actions; the approver cannot approve their own request where policy forbids it.
7. **Rollback / Compensation Support** — provide reversal only when the operation is genuinely reversible; otherwise mark it irreversible and require stronger confirmation.
8. **Command History** — searchable, filterable and exportable history with stable references.
9. **Live Progress** — real-time progress and per-target status, using the project's supported push/update mechanism.
10. **Server Routing** — route commands to the actual owner of a character, entity, world or service and handle ownership changes.
11. **Emergency Controls** — guarded emergency disable/stop actions with explicit scope, reason and audit.
12. **Permission Profiles** — reusable administrator role profiles and scoped grants.

Every bulk or scheduled command must revalidate permissions, targets, configuration revision and runtime state when it actually executes. A preview is not an authorization token and cannot bypass execution-time validation.

## 7.9 Reversibility and dangerous-action policy

Each command definition must declare:

- `Reversibility`: `REVERSIBLE`, `COMPENSATABLE`, or `IRREVERSIBLE`.
- `RiskLevel`: project-defined bounded scale.
- `RequiresConfirmation`.
- `RequiresApproval`.
- `AllowedScopes`.
- `RateLimitPolicy`.
- `RetryPolicy` and idempotency behavior.
- `ExecutionClass` from Section 7.7.

Examples: changing a title may be reversible; granting an item may require a compensating removal and may not be safely reversible after the item is traded/consumed; spawning an entity may be compensatable only while the entity remains under administrative control; broadcasting a notice is irreversible; a shutdown is operationally disruptive and must require confirmation/approval according to policy. Never promise a rollback that cannot restore all affected state.

## 7.10 Control Panel requirements

Add a dedicated **Live Actions** module to the standalone `OpenVSRO.ControlPanel.exe` (or the already selected Control Panel host if the current project has since established a different executable name). Do not make the old SMC or SroPanel the primary UI unless the project owner explicitly changes that decision.

Required screens/views:

- Live Action Dashboard: queue depth, processing counts, success/failure rates, active GameServers and health.
- Player Actions: character search, identity/ownership context, allowed actions and current state preview.
- World Actions: server/world/region selection, entity search and spawn/event controls.
- Game Systems: feature switches, rates, caps, rewards and effective configuration revision.
- Server Operations: reload status, notices, save/flush, graceful shutdown/restart and live statistics.
- Command Details: parameters, validation, approvals, lifecycle timeline, result and diagnostics.
- Command History: search by command, admin, target, type, time, server and outcome.
- Audit Viewer: immutable/audited administrative activity with role-based redaction.
- Configuration Manager: edit, validate, diff, stage, approve and apply settings with execution-class warnings.
- Permission Manager: roles, profiles, scopes and approvals.
- Scheduler: scheduled and conditional actions, execution history and cancellation.

UI controls must be generated from typed command definitions and permission metadata where practical. Disable or hide unavailable actions based on permissions and capability status, but the server must always enforce the same rules. Never let a UI-only toggle be treated as proof that a gameplay system is disabled.

## 7.11 Native client and packet synchronization

When an action changes state visible to a connected player, use the existing native GameServer-to-client update path and verified v1.188 packet definitions. Do not invent opcodes or packet layouts. Audit the corresponding original `sro_client` source and Media.pk2 resources when a new in-game management/player-facing UI is required.

Separate administrative commands from ordinary client gameplay requests. A client packet must not be trusted as an administrator command merely because it contains a command-like payload. Authenticate and authorize all administrative operations through the intended trusted Control Panel/admin channel. If GM commands are also exposed through the original native client, use the existing authenticated GM permission model and route them through the same typed command services; do not create a second implementation with weaker validation.

The client is a presentation and input endpoint. The GameServer remains authoritative for character/world/gameplay state.

## 7.12 Required source, database and asset audit

Before implementing each command group:

1. Locate the exact OpenVSRO source classes, methods, ownership and lifecycle.
2. Trace relevant packet handlers and client update packets.
3. Inspect the actual restored `SRO_VT_SHARD`, `SRO_VT_ACCOUNT` and `SRO_VT_LOG` backups and the actual database names in the user's environment; do not assume a reference database is identical.
4. Identify all related tables, columns, indexes, constraints, stored procedures, triggers, views, jobs and transaction behavior.
5. Inspect existing persistence and logging call sites.
6. Inspect relevant PK2/media/reference data and exact internal archive paths.
7. Identify runtime caches, entity ownership, thread affinity and cross-server routing.
8. Record evidence and confidence using the existing project evidence policy.
9. Add or update the Feature Catalog, Dependency Matrix, packet registry and test plan.

Use isolated restored backups and additive, reversible migrations. Never experiment against live databases. Never create a guessed stored procedure or SQL table based solely on an addon README or a reverse-engineering repository.

## 7.13 Feature Catalog and Dependency Matrix requirements

Create unique IDs for each individual action and supporting capability. At minimum, extend the Master Feature Catalog and Dependency Matrix with:

`FeatureID | Domain | ActionName | Description | LegacyActionMapping | EvidenceSource | EvidenceConfidence | OpenVSROSourceFiles | NativeClass/Method | OwningProcess | GameThreadRequirement | PacketIDs | ClientSourceFiles | PK2Resources | DatabaseObjects | DBTransaction | RuntimeDependencies | RoutingScope | Permission | Approval | Audit | Idempotency | Reversibility | RiskLevel | ExecutionClass | ReloadStrategy | CMPModule | SchedulerSupport | Metrics | TestCases | ImplementationStatus`

For every feature, explicitly mark the relevant dependencies across:

- Native C++ source and owning process.
- SQL tables, stored procedures, triggers, indexes, constraints and jobs.
- Client/server packets and original client source.
- PK2/media resources.
- Control Panel UI/API/SignalR or other existing push mechanism.
- Game thread, world/entity ownership and runtime synchronization.
- Scheduler, analytics, permissions, approvals and audit.
- Tests, telemetry, rollback/recovery and documentation.

Track status per layer. A command is not complete because a button exists, a queue row is inserted, or a server method compiles. End-to-end completion requires an authorized request, validation, correct routing, safe native execution, persistence, client/world synchronization where applicable, audit record and reproducible test evidence.

## 7.14 Required test and acceptance matrix

Provide automated and reproducible tests covering at least:

- Every individual Player, World, Game System and Server Operation action.
- Authorized, unauthorized and wrong-scope administrators.
- Invalid parameters, missing targets, stale entity IDs and ownership changes.
- Duplicate submission and idempotency-key replay.
- Concurrent conflicting commands against the same character/entity/configuration.
- GameServer restart/crash before claim, during execution and after execution but before result acknowledgement.
- SQL timeout, deadlock, connection loss and transaction rollback.
- Lease expiry, worker recovery, command expiry and cancellation.
- Bulk operations with partial success and bounded concurrency.
- Scheduled actions with permissions/target revalidation at execution time.
- Approval workflow, self-approval policy and revoked permissions.
- Reload validation failure, staged reload failure, atomic swap and restart-required classification.
- Inventory capacity, item stack limits, unique item identity, currency boundaries and persistence consistency.
- Character teleport, revive, guild/party changes and connected-client synchronization.
- World spawn/despawn, visibility updates, cleanup and duplicate prevention.
- Global gameplay switches enforced server-side, including attempts to bypass client UI.
- Graceful shutdown/restart, save/flush barriers and recovery.
- Audit completeness, redaction and tamper-resistance expectations.
- Performance under realistic command bursts and concurrent GameServer activity.

For each test, record source revision, database backup/schema revision, configuration revision, server build, test inputs, expected result, actual result, logs/trace IDs and pass/fail. Do not label a feature `OPENVSRO_RUNTIME_CONFIRMED` without reproducible target-runtime evidence.

## 7.15 Implementation order and gates

Implement this domain in staged increments, without changing the project's already established top-level priorities for Native AI Character Runtime and its dependent combat/navigation/progression work. The Live Action Engine is a parallel foundational management capability, but it must not destabilize the core server or bypass the AI architecture.

Recommended order:

**Stage A — Discovery and contracts**
- Audit existing GameServer command/event mechanisms and all 19 legacy actions.
- Map actual native services, DB objects, packets, client updates and ownership/threading constraints.
- Define command envelope, lifecycle, permissions, audit and execution classes.
- Complete Feature Catalog and Dependency Matrix before broad implementation.

**Stage B — Core command infrastructure**
- Durable submission, dispatcher, routing, queue/claim/lease, idempotency, structured results and audit.
- Control Panel Live Action dashboard and command history.
- Health checks, metrics and failure recovery.

**Stage C — Low-risk player actions**
- Notices, title/selected metadata, validated stat updates and other low-risk operations supported by source.
- Then inventory/item/currency actions with transaction and duplication tests.
- Then skills/buffs, teleport/revive, moderation and membership actions.

**Stage D — World actions**
- Native entity spawn/despawn and lifecycle.
- Monster/unique/NPC and ground item controls.
- Event zones, event lifecycle and supported world state.

**Stage E — Game system configuration**
- Authoritative enable/disable gates.
- Rates, rewards, level caps and mastery limits.
- Configuration versioning, validation and safe reload/restart workflows.

**Stage F — Server operations and advanced automation**
- Reload/save/shutdown/restart, statistics, scheduling, bulk actions, templates, conditional triggers and approval workflows.

At every stage, run integration and failure-recovery tests before expanding the command surface. Never ship UI controls for a command that has no verified native implementation; show it as unavailable/planned with an evidence-backed reason instead.

## 7.16 Legacy vSRO-ServerAddon reference inventory

The JellyBitz/vSRO-ServerAddon repository documents these 19 legacy action concepts. Preserve them as a traceability mapping only; map each one to the new typed command and verify its exact semantics against OpenVSRO v1.188:

1. Add Item.
2. Change Gold.
3. Change Hwan.
4. Teleport.
5. Teleport by WorldID.
6. Drop Item.
7. Transform Item.
8. Reload Character Information.
9. Add Buff.
10. Spawn Monster.
11. Spawn Monster by WorldID.
12. Change Body State.
13. Change Skill Points.
14. Change Guild Nickname.
15. Change Life State (Alive/Dead).
16. Change Experience.
17. Change Skill Point Experience.
18. Change PvP Cape.
19. Reduce HP/MP.

The Agent must create a mapping table `LegacyActionID → NewFeatureID → NativeService → CompatibilityStatus`. Numeric legacy IDs are not authoritative for the new engine. Keep an adapter only if an existing integration genuinely needs backward compatibility and the adapter can safely validate and translate requests.

The original addon also documents configuration examples such as level cap, stall price limits, party spawn probability, PK level requirements, death-drop probability, resurrection limits, NPC return limits, beginner marks, item magic-drop probability, job level cap, job-mob spawn switches, temple level, mastery caps, guild/union/storage limits, academy penalties, alchemy delays/astral behavior, CTF/Battle Arena rewards and participant limits, Agent capacity, unique logging and exploit fixes. Treat these as discovery leads for the Game Configuration Catalog, not proof that all settings exist in the user's current source or database.

## 7.17 Research references and reuse boundaries

- JellyBitz/vSRO-ServerAddon: https://github.com/JellyBitz/vSRO-ServerAddon
- Legacy README/action inventory: https://github.com/JellyBitz/vSRO-ServerAddon/blob/master/README.md
- Legacy command polling/dispatcher reference: https://github.com/JellyBitz/vSRO-ServerAddon/blob/master/vSRO-GameServer/AppManager.cpp
- Character runtime reference: https://github.com/JellyBitz/vSRO-ServerAddon/blob/master/vSRO-GameServer/Silkroad/Object/CGObjPC.cpp

The addon is useful for discovering live administrative operations and vSRO 1.188 behavior. Its injection, memory patching, hardcoded addresses, inline assembly and polling implementation are explicitly excluded from the target architecture. The repository reports an MIT license; verify the exact license file and preserve required notices before copying any code. Prefer independent native implementation using the actual OpenVSRO source.

- Edynu/Silkroad-Reimagined: https://github.com/Edynu/Silkroad-Reimagined
- World runtime reference: https://github.com/Edynu/Silkroad-Reimagined/blob/main/server/game/src/World.cpp
- Monster runtime reference: https://github.com/Edynu/Silkroad-Reimagined/blob/main/server/game/src/Monsters.cpp
- Navigation reference: https://github.com/Edynu/Silkroad-Reimagined/blob/main/game/src/NavPath.cpp
- Combat reference: https://github.com/Edynu/Silkroad-Reimagined/blob/main/game/src/Combat.cpp
- Server setup/reference architecture: https://github.com/Edynu/Silkroad-Reimagined/blob/main/docs/SERVER_SETUP.md

Silkroad-Reimagined is a separate reimplementation with its own client, protocol and database architecture. Its combat, navigation, world/entity lifecycle, interest-management and load-testing ideas may inform independent designs, but its SroBots are network load-test clients and are not the required Offline AI Character Runtime. Do not replace the project's native vSRO stack with its Vulkan client, custom TLS protocol or PostgreSQL runtime. Review its AGPL-3.0-or-later obligations before copying or combining code; concept-level research and independent implementation are preferred.

## 7.18 Final acceptance criteria

The Native Live Action Engine is accepted only when:

1. The full action catalog is represented by unique, traceable Feature IDs.
2. Every implemented action is backed by an actual native OpenVSRO service and verified v1.188 source behavior.
3. The Control Panel authenticates administrators and enforces scoped permissions and approvals.
4. Commands are durably accepted, safely routed and executed by the authoritative GameServer on the correct thread/owner.
5. Duplicate/retried submissions cannot accidentally duplicate non-idempotent effects.
6. Player/world/game-system changes preserve gameplay invariants and use native persistence.
7. Connected clients and world observers receive the correct native state updates.
8. Configuration reloads are validated and classified as live-safe, safe-reload or restart-required.
9. Server operations provide confirmed outcomes and recover safely from failures.
10. Command history, audit, metrics and diagnostics are available and permission-protected.
11. Automated tests cover normal, invalid, unauthorized, duplicate, concurrent and failure-recovery paths.
12. No injection, proxy, fake-session, clientless-bot or arbitrary packet/SQL bypass is required.
13. The Master Feature Catalog, Dependency Matrix, source register and implementation status are updated from evidence rather than assumptions.

**Non-negotiable rule:** build a real native management engine that invokes the same authoritative game logic as normal gameplay. Do not build a superficial GM panel that only writes SQL rows, inserts queue records without reliable execution, sends arbitrary packets, or toggles client UI while the server continues to allow the underlying gameplay action.

---

# PART 8 — SILKROAD-REIMAGINED & vSRO-SERVERADDON RESEARCH, EXTRACTION PLAN, AND NATIVE IMPLEMENTATION REQUIREMENTS

**Target project:** OpenVSRO, vSRO 1.188  
**Purpose:** Extract useful architecture, algorithms, runtime behavior, operational actions, configuration ideas, and test strategies from the two reference repositories without importing incompatible runtime stacks or prohibited injection techniques.  
**Repositories:**
- https://github.com/Edynu/Silkroad-Reimagined
- https://github.com/JellyBitz/vSRO-ServerAddon

This part extends the existing Paid Filter, OasisBot, SilkroadDoc, ferdoran/silkroad-docs, and Native Live Action Engine requirements. It does not replace or weaken any earlier requirement. The OpenVSRO target remains the existing native vSRO 1.188 source, original `sro_client`, and SQL Server databases. Do not migrate the project to a different client, wire protocol, database engine, or server implementation because a reference repository uses one.

## 8.1 Executive Decision — What to Reuse and What Not to Reuse

| Reference | Best value to OpenVSRO | Reuse approach | Do not import |
|---|---|---|---|
| Silkroad-Reimagined | Modern world/server architecture, combat and navigation algorithms, monster runtime, entity visibility/interest management, reference-data and asset parsing, performance/load testing, operational observability | Study as an architectural and algorithmic reference; independently implement compatible behavior in the existing OpenVSRO source | Its Vulkan client, custom TLS protocol, PostgreSQL runtime/schema, separate login/server stack, or its simulated network bots as offline AI |
| vSRO-ServerAddon | Concrete vSRO 1.188 gameplay configuration surface and examples of live GameServer actions | Use as a feature-discovery catalogue and behavioral reference; implement equivalent typed native services in OpenVSRO | DLL injection, memory patching, hardcoded addresses, vtable offsets, inline assembly, injected hooks, or its simplistic polling queue as the final production design |

**Mandatory engineering decision:** The two repositories are reference material, not replacement foundations. The agent must map every adopted concept to actual OpenVSRO 1.188 source files, database objects, packet handlers, runtime classes, and tests before implementation. Similar names or behavior in another repository are not proof that the same API, object layout, or database schema exists in OpenVSRO.

## 8.2 Repository A — Edynu/Silkroad-Reimagined

### 8.2.1 Repository identity and compatibility boundaries

The repository is a from-scratch Silkroad reimplementation using modern C++ (C++20) and vSRO 1.188 data as a reference. It is not a patch set for the original OpenVSRO GameServer or original Silkroad client. Its architecture includes a new Vulkan-based client, a custom TLS 1.3 communication protocol, PostgreSQL-oriented persistence, and its own server/login components. Its setup workflow consumes selected original vSRO 1.188 reference data and client assets, including a shard backup and map/navigation/reference files.

The repository is reported as AGPL-3.0-or-later. Before copying, adapting, linking, or distributing any code, the project owner must obtain a license review covering the exact files, dependencies, modifications, distribution model, and whether the resulting product is commercial or network-accessible. The default plan is to learn from concepts and independently implement them, not copy AGPL implementation code. Preserve provenance notes for every inspected source file.

**Compatibility rule:** Silkroad-Reimagined's data structures, protocol, database model, client assumptions, and runtime lifecycle must not be treated as binary- or source-compatible with OpenVSRO merely because both target vSRO 1.188 reference data.

### 8.2.2 High-value source areas to inspect

| Source area | What it can teach us | OpenVSRO destination / required work |
|---|---|---|
| `game/src/Combat.cpp` | Combat calculation decomposition, damage and combat-state handling, separation of calculation from presentation | Compare with existing GameServer combat/skill/damage paths; document formula parity and differences; implement only through native combat services |
| `game/src/NavPath.cpp` | A* pathfinding and navigation-path construction | Compare with OpenVSRO's existing navmesh, region, terrain, and movement code; build server-authoritative navigation for AI and world actors |
| `server/game/src/Monsters.cpp` | Monster runtime, AI lifecycle, spawn/behavior organization | Map to existing monster/object AI classes and spawn services; do not create a parallel monster authority |
| `server/game/src/World.cpp` | World entities, regions, navigation integration, visibility/interest management, observers, movement, world-grid updates, entity lifecycle | Map to GameServer world/region/object/view systems; use as a design reference for safe world updates and scalability |
| `server/common/include/sr/server/SqlServerBackup.h` | Offline SQL Server backup parsing and reference-data extraction techniques | Optional isolated research utility only; use SQL Server restore/catalog inspection as the authoritative audit path |
| `docs/SERVER_SETUP.md` | Setup validation, configuration organization, dependency and startup sequencing | Improve OpenVSRO setup/health checks and environment validation without adopting its server stack |
| `server/bots/src/main.cpp` and related bot code | Load-generation and simulated-client test methodology | Use for load/performance test design only; not as offline character AI |

The exact current paths and implementations must be re-checked against the checked-out commit. If a file has moved or changed, record the commit hash and actual path rather than silently assuming the paths above remain current.

### 8.2.3 World runtime and interest-management concepts to evaluate

The inspected `World.cpp` implementation exposes useful design ideas that should become explicit OpenVSRO audit questions:

1. **Entity identity and allocation:** entity IDs allocated with server-lane awareness; determine whether OpenVSRO has a similar allocator, uniqueness scope, reuse policy, and cross-server routing rules.
2. **Movement lifecycle:** movement legs, movement speed, buff effects, destination validation, movement completion, interruption, and observers. Compare all state transitions with existing native movement and packet synchronization.
3. **World regions and zones:** region grouping, dungeon/instance boundaries, event zones, and relationships between region IDs and world coordinates.
4. **Interest management:** which nearby entities each player can observe, how view limits are enforced, when entities enter/leave a player's view, and how state deltas are sent.
5. **Observer/watchers model:** track who must be notified when an entity spawns, moves, changes state, dies, despawns, or becomes visible/invisible.
6. **Grid/cell updates:** dirty-cell or version-based visibility recomputation; avoid recomputing every entity/player relationship every tick when a local change is sufficient.
7. **Runtime summaries:** maintain compact entity state needed for visibility and synchronization without repeatedly querying SQL or rebuilding expensive data.
8. **Tick scheduling:** identify per-frame/per-tick work, update frequency, expensive AI paths, and safe work budgets.
9. **Multi-server ownership:** define which GameServer owns a region/entity and how live actions route to the correct owner. Never assume that a Control Panel can mutate an entity on a non-owning process.
10. **World consistency:** define ordering and synchronization between spawn/despawn, movement, death, visibility, persistence, and player notifications.

These are investigation and design targets, not instructions to replace OpenVSRO's current world architecture without evidence. The agent must first produce a source-to-source mapping and benchmark current behavior.

### 8.2.4 Combat and navigation extraction requirements

**Combat:**
- Inventory the existing OpenVSRO attack, skill, buff, status-effect, damage, defense, resistance, critical, block, range, cooldown, and death pipelines.
- Compare the reference implementation's calculation stages and formula boundaries with the actual vSRO 1.188 behavior.
- Record any formula differences and prove compatibility against reference tables, existing server behavior, and controlled test cases.
- Keep combat calculations in the native GameServer combat pipeline. Offline AI must call the same authoritative combat services as a normal player or monster.
- Do not implement a second combat engine exclusively for AI or Control Panel commands.

**Navigation:**
- Audit original map/navmesh files, region coordinates, height data, blocked cells, dungeon maps, and any existing path or movement code.
- Evaluate A* pathfinding, navigation graph construction, region transitions, line-of-sight/collision checks, height resolution, path smoothing, and movement validation.
- Use pathfinding to produce server-authoritative movement intents and native world movement; do not simulate movement by sending client packets such as `0x7021` to make a bot appear to move.
- Add tests for unreachable destinations, blocked paths, region transitions, dungeon boundaries, moving targets, stale nav data, and path recalculation.
- Keep CPU and memory budgets explicit; cache reusable navigation data and avoid unbounded per-character path allocations.

### 8.2.5 Monster runtime and AI extraction requirements

Use the repository's monster runtime as a reference for lifecycle decomposition, but keep OpenVSRO's native object/monster authority. Audit and implement, as supported by the original source:
- Spawn registration, spawn-group ownership, spawn timers, respawn policy, and despawn policy.
- Idle, patrol, detect, chase, attack, return-home, evade, dead, and respawn state transitions.
- Aggro/target selection, threat or hate management if supported, target validity, range, line of sight, and region visibility.
- Skill selection, cooldowns, buffs, debuffs, status effects, and death/drop integration.
- Leash/home-region behavior, movement interruption, stuck detection, and navigation failure recovery.
- Unique-monster and event-monster special behavior.
- Safe interaction with spawn-rate changes, event shutdown, live despawn, and GameServer ownership.

Do not introduce behavior that changes vSRO 1.188 game rules without an explicit feature requirement and compatibility test.

### 8.2.6 SQL Server backup parser — optional, isolated utility

Silkroad-Reimagined contains a custom parser (`SqlServerBackup.h`) for reading selected uncompressed SQL Server backup structures and extracting reference data. The inspected implementation describes reading 8 KB pages, allocation metadata such as PFS, system catalogs, in-row records, code pages including CP1252/CP949, UTF-16, and primary-key information. Its documented limitations include compressed backups/pages and off-row large-value data. The repository reports a validation exercise against a SQL Server 2022 export with a large row/table set and a known large-value/diagram difference.

**Decision:** This is not the authoritative way to audit or migrate the user's production databases. Prefer restoring each `.bak` into an isolated supported SQL Server instance, then inventorying tables, columns, keys, indexes, constraints, views, stored procedures, functions, triggers, jobs, permissions, and dependencies using SQL Server metadata and scripted definitions.

The parser may be considered only as an optional offline read-only utility for reference-data extraction when SQL Server is unavailable. If considered, require:
- Separate tool/process; never run inside GameServer.
- Read-only access to a copied backup; never modify source backups.
- Explicit rejection/reporting of unsupported compression, off-row LOB, page, record, collation, and code-page cases.
- Checksums, bounds checks, corruption detection, and test fixtures from SQL Server-generated backups.
- Cross-validation against SQL Server query results for every supported data type and table shape.
- Clear statement that partial parsing is not a complete database audit.

### 8.2.7 SroBots are load-test clients, not offline AI

The `SroBots`/server-bot material in this repository represents simulated network clients for load testing and server performance measurement. It does not satisfy the project's Native AI Character Runtime requirement. Do not classify it as server-side offline hunting, persistent character simulation, or an alternative to a native AI actor.

Use load-test concepts for:
- Connection and login load generation.
- Concurrent player/session simulation.
- World population and entity density tests.
- Packet/traffic volume and server tick-pressure measurement.
- Reproducible test scenarios and performance telemetry.

Keep the project's Offline AI Character Runtime separate: it must be a native server-owned character/actor, progress while no client connection exists, use the same GameServer gameplay services, persist authoritative state, and resume correctly after reconnect or server restart.

### 8.2.8 Additional implementation ideas to evaluate

- PK2 and game-reference data readers/parsers.
- Quest/reference-data parsing and validation.
- Map/terrain/nav data validation.
- Configuration schema validation and startup diagnostics.
- Structured logs, runtime metrics, health checks, and performance counters.
- Deterministic load tests and reproducible world scenarios.
- Region/entity visibility benchmarks and stress tests.
- Startup dependency checks and clear failure reporting.

Every item must be mapped to existing OpenVSRO modules and actual requirements. Avoid adding a second parser or telemetry stack if an equivalent, reliable implementation already exists.

## 8.3 Repository B — JellyBitz/vSRO-ServerAddon

### 8.3.1 Repository identity and compatibility boundaries

`JellyBitz/vSRO-ServerAddon` targets vSRO 1.188 and contains GameServer/ShardManager customizations and runtime actions. Repository metadata identifies it as C++ with an MIT license. Its implementation is based on DLL injection and runtime modification of existing server binaries, including hardcoded addresses, memory patching, vtable-index assumptions, and x86-specific techniques.

This makes it highly useful for discovering which live operations and configuration switches server operators expect, but its implementation technique is expressly incompatible with this project's native-source requirement.

**Hard prohibition:** Do not copy or recreate its injection mechanism in OpenVSRO. No injected DLL, remote-thread injection, process-memory writes, detours, inline hooks, hardcoded executable addresses, vtable patching, or inline assembly as a substitute for native source changes. Implement functionality in the actual GameServer/ShardManager source and normal service lifecycle.

MIT licensing is more permissive than AGPL, but any copied source still requires preserving copyright/license notices and reviewing dependencies and attribution. Prefer behavior-level reimplementation unless a specific file is approved for copying.

### 8.3.2 Live action queue behavior observed in AppManager

The inspected `vSRO-GameServer/AppManager.cpp` implements a SQL-backed command polling mechanism. The observed flow is:
1. Connect to SQL Server using configured ODBC connection information.
2. Read a configurable table name (`DB_SHARD_FETCH_TABLE`, with `_ExeGameServer` as a default in the inspected code).
3. Wait before beginning polling (the inspected implementation includes an initial delay of approximately 60 seconds).
4. Create the command table if missing, with fields including `ID`, `Action_ID`, `Action_Result`, `CharName16`, and `Param01` through `Param08`.
5. Use a process-instance identifier/mutex approach to create a per-process table name suffix.
6. Select rows whose result is `UNKNOWN` and dispatch each row through a `switch` on the action ID.
7. Update the result by command row ID.
8. Poll repeatedly with an approximately 100 ms sleep interval.

This proves a practical pattern for remote live operations, but it is not a production-grade queue design to copy unchanged. The inspected approach raises concerns that must be explicitly addressed in OpenVSRO:
- No robust transactional claim/lease protocol is evident in the simple polling flow.
- Concurrent GameServer workers/processes may race to claim the same pending command unless ownership is atomic.
- Per-process table naming complicates central monitoring, migrations, and routing.
- A simple result enum does not adequately describe retries, timeouts, partial execution, cancellation, or recovery.
- No strong idempotency contract is apparent for non-repeatable actions such as item/gold grants.
- String-built SQL and concatenated values create injection and quoting risks; use parameterized statements.
- Credentials must not have insecure defaults such as sample `sa` credentials; use protected configuration and least privilege.
- A fixed polling loop can create unnecessary database load and adds latency; use an explicit transport/queue design appropriate to the existing server architecture.
- Startup delay should be replaced with readiness/health checks and controlled backoff.
- Command validation, authorization, audit, rate limiting, and payload versioning must be designed as first-class concerns.

**OpenVSRO decision:** Reuse the idea of typed remote actions and explicit execution results. Do not copy the table-per-process or simplistic polling implementation as the final engine. Prefer a central command store plus safe dispatch to the owning GameServer, with an atomic claim/lease, idempotency, status transitions, and durable audit. Select transport only after inspecting the existing source/network/service architecture; do not invent an unnecessary microservice stack.

### 8.3.3 Original action catalogue — 19 confirmed action categories

The following action IDs and meanings are reported by the addon's README/AppManager and are a compatibility/discovery reference. Verify exact parameter semantics, validation, and side effects from the checked-out source before implementing compatibility. Do not assume an action ID alone defines a stable public API.

| Legacy Action ID | Action | Native OpenVSRO service target |
|---:|---|---|
| 1 | Add Item | Inventory/Item Grant Service |
| 2 | Change Gold | Character Currency Service |
| 3 | Change Hwan | Character Hwan/appearance-related service; verify exact game meaning and field |
| 4 | Teleport | Character Movement/Teleport Service |
| 5 | Teleport by WorldID | World/Region Teleport Service |
| 6 | Drop Item | Inventory-to-world Drop Service; validate ownership and destination |
| 7 | Transform Item | Item Transformation Service; validate recipe and item state |
| 8 | Reload Character Information | Character Runtime Refresh/Reload Service |
| 9 | Add Buff | Skill/Status Effect Service |
| 10 | Spawn Monster | World Spawn Service |
| 11 | Spawn Monster by WorldID | World/Region Spawn Service |
| 12 | Change Body State | Character State/Appearance Service; verify exact semantics |
| 13 | Change Skill Points | Character SP Service |
| 14 | Change Guild Nickname | Guild/Character Display Service |
| 15 | Change Life State (Alive/Dead) | Character Life/Revive/Death Service; protect death/drop rules |
| 16 | Change Experience | Character EXP/Level Progression Service |
| 17 | Change Skill Point Experience | Character SP Progression Service |
| 18 | Change PvP Cape | PvP/Appearance Service |
| 19 | Reduce HP/MP | Character Vitality Service |

The agent must inspect each action's complete source implementation, including all parameters, defaults, range checks, runtime calls, persistence, notifications, and error handling. Mark any undocumented or ambiguous behavior as unresolved rather than guessing.

### 8.3.4 Configuration and gameplay switches to discover

The addon README exposes a broad configuration surface. The following are discovery categories, not an instruction to blindly recreate every switch. The agent must inventory the actual setting name, default, type, valid range, source dependency, persistence, and runtime reloadability.

**Character progression and caps**
- Maximum character level.
- Mastery caps/limits.
- Job level maximum.
- Skill point and experience behavior.
- Beginner mark/indicator.
- Temple/event level restrictions.

**Economy, drops, and item systems**
- Stall price limit.
- Death item-drop probability.
- Item magic/blue drop probability.
- Gold/drop rate settings.
- Alchemy fuse delay and Astral-related behavior.
- Message-box price and related exchange constraints.

**World, mobs, and spawn behavior**
- Party mob spawn probability.
- Job mob spawn enable/disable.
- NPC return/death behavior.
- Respawn-at-same-point limits.
- High-rate behavior fixes.
- Unique spawn and event-related behavior.

**PvP, guild, party, and social limits**
- PK level requirement.
- Guild member and storage limits.
- Union limits.
- Academy penalty behavior.
- Guild points.
- Party matching timeout and related behavior.

**Events and rewards**
- Capture the Flag (CTF) rewards and minimum participants.
- Battle Arena (BA) rewards and minimum participants.
- Event eligibility and level restrictions.
- Event-specific timers, reward tables, and participation rules.

**Exploit and stability fixes**
- Exchange attack-cancel behavior.
- Invisibility/invincibility exploit fixes.
- Alchemy and item state validation.
- Unique logging and event diagnostics.
- Agent capacity and high-rate stability fixes.

Do not assume that every listed setting is supported by the current OpenVSRO source. Some may be patches to proprietary binary behavior, some may already exist natively, and some may require a source-level implementation. Classify each item accordingly.

### 8.3.5 ShardManager and multi-process considerations

The addon also reports ShardManager-side changes such as maximum character counts, union limits, event minimum participant counts, party matching timeout fixes, and guild points. These are not necessarily GameServer-only settings.

For every candidate setting/action, determine the correct authority:
- Login/ShardManager for account, shard selection, character-slot, and admission limits.
- GameServer for live character, world, combat, monster, event, and gameplay state.
- Agent/Gateway or other server process only when the original source demonstrates that it owns the relevant behavior.
- SQL Server for durable configuration and historical records, not as a substitute for runtime execution.

Document cross-process propagation, ownership, consistency, and restart behavior. A setting must not be written to the wrong process merely because its UI page is convenient.

### 8.3.6 Client README and client modifications

`README.CLIENT.md` documents client-side changes/patching in the addon context. Treat it only as a dependency-discovery reference for understanding which visual or protocol changes an addon feature expected. Do not adopt client injection or binary patching as the implementation path. OpenVSRO's client-facing features must be implemented through the existing original client source and its supported native UI, packet, media/PK2, and text/resource pipelines, with server-authoritative validation.

## 8.4 Consolidated Native Live Action Engine — expanded specification

The previously defined Native Live Action Engine remains mandatory. This section binds the 19 legacy addon operations and the broader action catalogue into one typed, versioned, audited command system.

### 8.4.1 Player Live Actions

Implement or explicitly classify the following capabilities:
- Change character level.
- Change STR/INT.
- Change HP/MP and other supported vitality values.
- Add/remove skills.
- Add/remove buffs/status effects.
- Add/remove items.
- Update inventory safely.
- Update equipment safely.
- Update Gold/Silk and other supported currencies.
- Update Hwan-related state after verifying exact semantics.
- Change character title.
- Change PvP state/cape where supported.
- Change character position and teleport to a validated destination/town.
- Revive character using native life-state rules.
- Kick/disconnect player.
- Freeze/unfreeze character using a defined server-side state/control mechanism.
- Change supported character appearance/body state.
- Change guild/party membership through native social services.
- Change EXP/SP and progression values.
- Reload/refresh character runtime information without duplicating or corrupting state.
- Drop/transform items using the same ownership, binding, and transaction rules as normal gameplay.

### 8.4.2 World Live Actions

- Spawn/despawn monsters.
- Spawn unique monsters.
- Spawn NPCs where the native world supports dynamic NPCs.
- Spawn ground items with ownership, expiration, and pickup rules.
- Spawn/remove supported event objects.
- Remove a world entity safely.
- Change monster HP/level only where the runtime model supports it safely.
- Reset monster AI/state.
- Force respawn subject to spawn-group and event rules.
- Change spawn rate with bounds and safe application.
- Change monster aggression/AI settings where supported.
- Start/stop world events.
- Open/close event zones with participant and exit handling.
- Change weather/world time only if native source and client presentation support it.
- Route every world action to the GameServer that owns the target region/entity.

### 8.4.3 Game System Live Actions

- Enable/disable Alchemy.
- Enable/disable Job system.
- Enable/disable PvP.
- Enable/disable Guild War.
- Enable/disable Party Matching.
- Enable/disable Unique spawns.
- Enable/disable Trading.
- Enable/disable NPC services.
- Enable/disable Item Mall services.
- Change EXP/SP/Drop rates.
- Change Gold drop rates.
- Change Alchemy rates.
- Change event rewards.
- Change level cap.
- Change mastery limits.
- Apply only after dependency validation and classification as live-safe, safe-reload-required, or restart-required.

### 8.4.4 Server Operations

- Reload Game Configuration.
- Reload Reference Data.
- Reload Event Configuration.
- Reload Spawn Configuration.
- Reload Drop Tables.
- Reload Skill Settings.
- Broadcast Notice.
- Broadcast System Message.
- Graceful Shutdown.
- Graceful Restart.
- Save/Flush Runtime State.
- Get live server statistics.

### 8.4.5 Additional Control Panel operations

- Scheduled actions and recurring action schedules.
- Bulk actions with preview, batching, rate limits, and partial-result reporting.
- Reusable action templates.
- Conditional actions with explicit, bounded conditions.
- Dry-run/action preview for commands that support it.
- Dual-approval workflow for dangerous or high-impact actions.
- Reversal/compensation only for actions explicitly designed to support it.
- Searchable command history and per-target history.
- Live progress/status updates.
- GameServer/region routing and ownership display.
- Emergency controls with protected permissions and confirmation.
- Permission profiles and action-specific scopes.
- Maintenance mode and admission control where supported.

## 8.5 Required Command Architecture

The target architecture is:

1. **OpenVSRO Control Panel:** administrator authentication, role/permission checks, action forms, previews, approvals, history, live progress, and metrics.
2. **Live Action API / Command Dispatcher:** typed request contracts, schema/version validation, authorization, target resolution, idempotency, rate limiting, audit creation, and routing.
3. **Durable Command Store / Queue:** durable command envelope and state transitions; atomic claim/lease; retry policy; expiry; cancellation rules; result storage.
4. **GameServer Command Queue:** routes to the process owning the character/entity/region and schedules execution on the correct game/world thread.
5. **Native Domain Services:** Player Services, Inventory/Item Services, Skills/Status Services, Combat Services, World/Spawn Services, Event Services, Game System Services, and Server Operations.
6. **SQL Server + Runtime State:** persistence, configuration, command history, audit, and authoritative durable records. Runtime state remains owned by the appropriate server process.
7. **Client Synchronization:** use the original native packet/update pathways so connected clients see authoritative changes; do not spoof a client-side result.

The Control Panel must not update a character's SQL row and assume the GameServer will automatically reload or notify the client. The command must execute through the same native gameplay service used by normal gameplay, then persist and publish the correct state changes.

### 8.5.1 Command envelope

Every command contract must define at minimum:
- `CommandId` (globally unique and stable across retries).
- `CommandType` and `ContractVersion`.
- `RequestedBy` administrator identity.
- `RequestedAt`, optional `NotBefore`, and optional expiry.
- Target type and target identity (character/entity/region/server/system).
- Target GameServer/process/region when applicable.
- Typed, validated parameters (not arbitrary SQL or arbitrary packet bytes).
- Permission scope and approval references.
- Idempotency key and deduplication policy.
- Correlation/trace ID.
- Execution priority and bounded rate limit.
- Status, attempt count, lease/claim owner, and timestamps.
- Result code, safe human-readable message, structured result payload, and error details.

### 8.5.2 Command lifecycle

Minimum states: `Pending`, `Approved` (when required), `Processing`, `Succeeded`, `Failed`, `Cancelled`, `Expired`, and `RetryScheduled`. Define allowed transitions and ensure they are enforced atomically. A command must not be marked successful before the native service confirms the operation and required persistence/notification steps have completed.

### 8.5.3 Reliability and concurrency

- Atomic claim/lease to prevent multiple workers from executing the same command concurrently.
- Lease expiration and safe recovery after GameServer process failure.
- Idempotency/deduplication for grants, currency changes, rewards, and all non-repeatable actions.
- Exactly-once execution must not be claimed unless the implementation can prove it; prefer at-least-once delivery with idempotent handlers and durable operation keys.
- Define transaction boundaries across command status, gameplay persistence, and audit records.
- Define compensation for partial failures; never blindly retry a non-idempotent action.
- Use parameterized SQL and least-privilege database credentials.
- Protect command payloads and administrator secrets; never log passwords or tokens.
- Use bounded retries, exponential backoff, dead-letter/manual-review states, and operator-visible diagnostics.
- Ensure a slow or failing command cannot block the GameServer world thread indefinitely.

### 8.5.4 Threading and ownership

All mutations to characters, monsters, NPCs, items, events, and world state must execute on the owning GameServer's correct thread or through its established synchronization mechanism. The command dispatcher may validate and route off-thread, but it must not mutate world objects directly from a web/API thread or arbitrary SQL worker. Cross-process operations require explicit routing and acknowledgements.

### 8.5.5 Safety classification

Every configuration/action must be assigned one of these classifications:
- `LIVE_SAFE`: can be applied immediately without invalidating active runtime state.
- `LIVE_VALIDATED`: can be applied immediately after explicit validation and synchronization.
- `SAFE_RELOAD_REQUIRED`: requires a controlled reload boundary and dependency checks.
- `RESTART_REQUIRED`: requires a planned process restart because the runtime captured immutable startup state or has no safe reload path.
- `UNSUPPORTED`: cannot be implemented safely with current source/runtime evidence.
- `REQUIRES_SOURCE_IMPLEMENTATION`: desired capability is not yet present and needs native code changes.

The classification must be evidence-based. Do not mark a setting live-safe because it is stored in a database or appears in a Control Panel form. For each setting, document dependencies, active references, cache invalidation, in-flight operation handling, rollback/compensation, and restart impact.

### 8.5.6 Reversibility and approvals

Every action must declare `Reversible`, `Compensatable`, or `Irreversible`, plus its risk level. Examples such as adding currency, granting an item, dropping an item, killing a monster, broadcasting a notice, or changing guild membership have different reversal semantics. Do not promise generic rollback. For high-risk operations require explicit confirmation, reason text, and optionally a second administrator's approval.

## 8.6 Integration with the Feature Catalog and Dependency Matrices

Add the two repositories and this extraction plan to the existing master Feature Catalog and matrices. Do not create an isolated, disconnected feature list.

For each extracted feature, record:
- Feature ID and domain.
- Source repository, inspected path, commit hash, and license.
- Whether the input is behavior reference, algorithm reference, test reference, or approved source reuse.
- Existing OpenVSRO source file/class/method mapping.
- Required new native classes/services and ownership.
- SQL tables, stored procedures, triggers, views, indexes, jobs, and migration requirements.
- Packet/opcode/client UI/media/PK2 dependencies where applicable.
- Runtime thread, GameServer ownership, region/entity routing, and persistence behavior.
- Control Panel screens, API contract, permission, audit, and approval needs.
- Live-safety classification and restart/reload dependencies.
- Unit, integration, compatibility, load, failure-recovery, and regression tests.
- License/provenance status and whether implementation must be independent.
- Acceptance criteria and evidence of completion.

Update the Dependency Matrix categories as applicable: Native Source, GameServer, ShardManager, Agent/Gateway, SQL DB, Stored Procedure, Trigger, Packet, Original Client UI, Media/PK2, Control Panel, API, SignalR/live updates, Scheduler, Permissions, Audit, Analytics, Plugin/Extension, Automation, and Tests.

## 8.7 Mandatory audit-first workflow for these repositories

Before coding, the agent must:
1. Record the exact commit hashes and license files for both reference repositories.
2. Enumerate the relevant source trees and dependencies; inspect actual implementations rather than relying only on README descriptions.
3. For every proposed feature, locate the corresponding OpenVSRO 1.188 source implementation or document that it is missing.
4. Inspect original OpenVSRO SQL Server database backups in an isolated SQL Server environment; do not infer schemas from another repository.
5. Audit original client source and assets for any required native UI/packet/media support.
6. Produce a gap matrix: `Already Native`, `Partially Present`, `Reference Only`, `Requires New Native Implementation`, `Not Compatible`, or `Rejected`.
7. Produce a license/provenance report before copying any source.
8. Produce a threat/safety review for commands that modify player data, world state, configuration, or server lifecycle.
9. Build a test plan before implementation and preserve baseline behavior.
10. Only then implement in small, reviewable, production-ready increments.

## 8.8 Required tests and acceptance criteria

### Live Action Engine tests
- Every legacy action ID is mapped, implemented or explicitly unsupported, and has parameter/side-effect documentation.
- Duplicate delivery of an item/currency grant does not duplicate the grant.
- Two workers cannot claim and execute one pending command concurrently.
- A command routes to the correct GameServer/region owner.
- A web/API thread cannot directly mutate a live character/world object.
- GameServer restart during processing recovers without losing or duplicating the action.
- SQL failure, timeout, deadlock, disconnect, and partial persistence are handled and visible.
- Unauthorized, expired, malformed, out-of-range, and unapproved commands are rejected.
- Audit records identify requester, target, requested values, actual result, and timestamps.
- Connected clients receive correct native state updates after a successful action.
- Offline characters and non-player entities are handled according to explicit ownership and persistence rules.

### World/navigation/performance tests
- Entity spawn/despawn and visibility transitions remain consistent across region boundaries.
- Observer/watchers receive correct updates when entities move, die, despawn, or become visible/invisible.
- Pathfinding handles blocked, unreachable, dungeon, and region-transition cases.
- Monster AI transitions do not leave invalid targets or stuck actors.
- Spawn-rate and event changes do not corrupt existing spawn groups or active events.
- Load tests cover high entity counts, player visibility, monster AI, navigation requests, and command bursts.
- Metrics expose tick duration, queue depth, command latency, entity counts, pathfinding cost, and database latency.

### Release acceptance
- No DLL injection, process-memory patching, arbitrary packet injection, or clientless-network-bot dependency is introduced.
- No migration to PostgreSQL, custom TLS, or the Silkroad-Reimagined server/client stack occurs as a side effect of this research.
- SQL Server remains the authoritative database platform for this project.
- The original OpenVSRO 1.188 source and original client remain the compatibility target.
- Every new action is tested against normal gameplay services and persistence.
- License/provenance checks are completed before any reference code is copied or distributed.

## 8.9 Reference links and provenance register

### Silkroad-Reimagined
- Repository: https://github.com/Edynu/Silkroad-Reimagined
- Combat reference: https://github.com/Edynu/Silkroad-Reimagined/blob/main/game/src/Combat.cpp
- Navigation reference: https://github.com/Edynu/Silkroad-Reimagined/blob/main/game/src/NavPath.cpp
- Monster runtime reference: https://github.com/Edynu/Silkroad-Reimagined/blob/main/server/game/src/Monsters.cpp
- World runtime reference: https://github.com/Edynu/Silkroad-Reimagined/blob/main/server/game/src/World.cpp
- SQL Server backup parser reference: https://github.com/Edynu/Silkroad-Reimagined/blob/main/server/common/include/sr/server/SqlServerBackup.h
- Server setup documentation: https://github.com/Edynu/Silkroad-Reimagined/blob/main/docs/SERVER_SETUP.md
- Simulated server bots: https://github.com/Edynu/Silkroad-Reimagined/blob/main/server/bots/src/main.cpp

### vSRO-ServerAddon
- Repository: https://github.com/JellyBitz/vSRO-ServerAddon
- Feature/configuration README: https://github.com/JellyBitz/vSRO-ServerAddon/blob/master/README.md
- GameServer action queue: https://github.com/JellyBitz/vSRO-ServerAddon/blob/master/vSRO-GameServer/AppManager.cpp
- Character runtime reference: https://github.com/JellyBitz/vSRO-ServerAddon/blob/master/vSRO-GameServer/Silkroad/Object/CGObjPC.cpp
- Client README (reference only; no injection/patching adoption): https://github.com/JellyBitz/vSRO-ServerAddon/blob/master/README.CLIENT.md

**Final instruction to the implementation agent:** Treat Silkroad-Reimagined as a modern architecture/algorithm/performance reference and vSRO-ServerAddon as a vSRO 1.188 live-action/configuration discovery reference. Extract the useful ideas, verify each against the actual OpenVSRO source and SQL Server databases, then implement the required behavior natively. Preserve the complete earlier Master Specification. Do not replace the original client/server/database architecture, do not use injection, and do not mistake simulated network bots for the required offline Native AI Character Runtime.


---

# PART 9 — SRODEVS-DOCS & FILE2PK2: PROTOCOL, CLIENT ASSET, NAVIGATION, AND PK2 PIPELINE RESEARCH

**Target remains OpenVSRO vSRO 1.188, the existing native server/client source, and SQL Server.** This part adds two complementary references: `JellyBitz/srodevs-docs` is a technical knowledge base for Silkroad file formats, packet layouts, client behavior, Lua/CScript, and navigation assets; `JellyBitz/File2Pk2` is a small .NET Framework utility and source implementation for importing/replacing files inside the correct client PK2 archive. Neither repository is a replacement game server, and neither authorizes changing the project's native-only architecture.

## 9.1 Executive decision — what to take

| Reference | Main value | Adopt into OpenVSRO? | Boundary |
|---|---|---|---|
| `JellyBitz/srodevs-docs` | Organized reverse-engineering documentation for client/server file formats, packet structures, scripts, and client internals | YES, as a versioned research/reference corpus and validation checklist | Documentation is evidence, not proof that every structure/opcode matches this exact OpenVSRO 1.188 build |
| `JellyBitz/File2Pk2` | PK2 archive import/update workflow, archive stream implementation, Blowfish-based PK2 handling, CLI automation | YES, as a design/reference for a safe PK2 asset pipeline and optional developer utility | Do not blindly copy its archive writer into production; audit correctness, crash safety, encoding, archive compatibility, and licensing first |

These repositories complement (not replace) the earlier references:
- OasisBot and Silkroad-Reimagined contribute behavior/algorithm and navigation/world-runtime ideas.
- DuckSoup contributes protocol/reference-data and plugin/API design ideas, subject to its license and proxy boundary.
- vSRO-ServerAddon contributes a vSRO 1.188 feature/action discovery list, but its injection implementation is prohibited.
- SRO Developing Docs contributes protocol/file-format facts and client scripting knowledge.
- File2Pk2 contributes a practical PK2 content import/update workflow.

## 9.2 SRO Developing Docs — repository map and extraction plan

Repository: https://github.com/JellyBitz/srodevs-docs
GitBook: https://srodevs.gitbook.io/docs

The repository organizes material into `file-formats/`, `packets/`, `client/`, `lua.md`, and `cscript.md`. Its contents include:

1. File formats: PK2 pack files; binary mesh/skeleton/animation/resource/material/compound-resource formats; map project and object indexes; tile maps; navigation mesh (`.nvm`); terrain mesh/texture; environment; dungeon and dungeon AI-navigation data; client settings/configuration files.
2. Packets: global, gateway, download, and agent protocols; handshake, login, character selection, movement, entity state, chat, skills, buffs, quest scripts, weather/time, logout, and related request/ack/update messages.
3. Client internals: Silkroad security/protocol documentation and client behavior notes.
4. Lua: NPC/player interaction scripts, dialogue pages, item requirements/rewards, quest/event callbacks, and menu flow.
5. CScript: client-side cinematic/script command reference.

### 9.2.1 File-format knowledge to extract

Create a machine-readable `Reference/FileFormats/` catalog and a human-readable format specification. For every format, record:
- Extension and archive location (inside PK2 or external file).
- Header/signature and version fields.
- Field offsets, widths, signedness, endianness, string encoding, alignment, and padding.
- Record counts, offsets, pointer/chain semantics, and size limits.
- Compression/encryption rules and key source, if any.
- Cross-file references (for example resource IDs to `object.ifo`, object strings, tile IDs, regions, and map metadata).
- Which parser/writer exists in OpenVSRO already, and what tests prove compatibility.
- Known unknown fields and confidence level; never silently assign meaning to unknown bytes.

High-value formats to audit first:
- `.pk2`: archive header, directory blocks, file entries, chained blocks, file data allocation, encryption/checksum behavior.
- `.nvm` / `JMXVNVM`: walkable cells, blocked tiles, internal/global edges, region connections, object references, height map, plane types, and dungeon/terrain navigation.
- `mapinfo.mfo`, `object.ifo`, `objectstring.ifo`, `objext.ifo`, `tile2d.ifo`, terrain `.m` / `.t`, environment and dungeon files: world geometry, visual object placement, collisions, resource lookup, region mapping, and environment.
- `.bms`, `.bsk`, `.ban`, `.bsr`, `.bmt`, `.cpd`, `.ddj`, `.2dt`, `.efp`: renderable assets, skeleton/animation, materials, textures, interface templates, and effects.
- External client configuration such as `silkcfg.dat`, options, window positions, chat blocking, and GM warp points: distinguish local settings from PK2 content and server-authoritative settings.

**Important validation note:** the published JMXVNVM document contains a suspicious HeightMap loop example (`97 * 9`) while the accompanying ImHex definition uses `97 * 97`. Treat the actual binary corpus and independent parsers as authoritative; flag this discrepancy and resolve it through fixture-based tests before implementing a reader. Do not copy documentation typos into production code.

### 9.2.2 Navigation and world runtime value

The `.nvm` documentation is particularly valuable for the Native AI Character Runtime and server world model. Extract the concepts needed to build:
- Region-aware navigation graph and cross-region edge traversal.
- Walkable-cell lookup and point-to-cell mapping.
- Collision/blocked-tile checks and obstacle-aware path validation.
- Height resolution and terrain/dungeon coordinate conversion.
- Static map-object collision associations.
- Dungeon-specific navigation handling.
- Validation tools that compare server movement/path results against the original client navigation assets.

Do not mistake the documented binary format for a complete pathfinding implementation. Build and test the actual pathfinding/runtime layer separately: A*, path smoothing, dynamic obstacle handling where supported, movement speed/turn constraints, region transitions, stuck detection, and server-side movement authority. Reconcile this with the earlier OasisBot and Silkroad-Reimagined navigation research.

### 9.2.3 Packet documentation — how it benefits native development

Use packet docs as a protocol contract/reference for the original client-server boundary, not as a reason to build a proxy or inject packets. The packet catalog can help the agent:
- Map client requests to native server handlers and server responses.
- Identify required response/update messages after a server-side action.
- Validate login/character selection and lifecycle transitions.
- Understand movement, rotation, entity visibility, chat, skills, buffs, inventory, quest, weather, and logout message shapes.
- Build packet serialization/deserialization fixtures and regression tests.
- Trace which client-visible state updates are required after native GameServer services change a character or world entity.

For each documented packet, create a `Packet Contract` record with opcode, direction, exact vSRO version/build, payload schema, conditional fields, string encoding, entity ownership, source handler, response packet(s), and test capture/fixture. Resolve every opcode against the OpenVSRO source dispatch/handler implementation and captured traffic from the exact target client/server build. If docs and source disagree, record both and use source plus reproducible captures to resolve the mismatch.

**Do not implement** a MITM proxy, arbitrary packet injection, packet rewriting, client hooks, DLL injection, memory reads, or a network-client bot as part of this work. Do not use undocumented packet construction as a shortcut for Live Actions. The server must execute gameplay behavior through its own native services; packet code only communicates the resulting authoritative state to legitimate connected clients.

The older security guide is educational reverse-engineering material. Its examples and security assumptions may be stale or specific to a different build. Do not treat example handshake/security code as production cryptography, and do not weaken or bypass authentication/security checks. Audit the actual 1.188 implementation and use the existing source's supported networking/security components.

### 9.2.4 Lua and CScript — gameplay content and original client integration

Extract the Lua reference into a script API catalog:
- NPC dialogue/event definitions and menu paging.
- Quest and event interaction callbacks.
- Item requirement/consumption and reward declarations.
- Inventory inquiry and item-count semantics.
- Conditional branches, return values, and termination behavior.
- Script-to-stored-procedure or script-to-server-service calls, where evidenced by the actual source/database.

Use CScript documentation to understand existing client-side cinematic/script commands and asset references. Keep the distinction clear:
- Server-side Lua/gameplay logic is authoritative for rewards, quest state, item consumption, progression, and validation.
- Client-side CScript is presentation/interaction support and must not become the authority for gameplay or economy.
- Original Silkroad client UI work must use the original client/media/resource conventions already present in the project. Do not replace the client with a custom renderer or overlay.

For every script function, record its signature, parameter types, side effects, caller, data dependencies, error behavior, and whether it is server- or client-side. Test actual script execution against the target build; documentation examples alone do not prove a function is available.

### 9.2.5 Client architecture and UI implications

Use client documentation to build a dependency map for original UI and asset integration:
- Window/control types and resource templates.
- Side icons, menus, dialog layouts, textures, fonts, and effect assets.
- UI event routing and lifecycle.
- Client-to-server request and server-to-client update relationships.
- Media text/codename localization and asset lookup.

For the user's in-client systems, investigate why a side icon or button can close/crash the client before adding more UI. Verify asset references, control creation/destruction lifecycle, event handler registration, packet/state assumptions, and compatibility with the exact original client. Do not assume a valid `.2dt` or icon asset is sufficient to make a control safe.

## 9.3 File2Pk2 — what it actually does

Repository: https://github.com/JellyBitz/File2Pk2

The README describes a small utility that imports files into the appropriate `.pk2` based on their directory hierarchy. It supports drag-and-drop and command-line use, accepts a client directory and PK2 key, can restrict updates to existing archive paths (`--override-only`), and states that `GFXFileManager.dll` is not required.

The inspected project targets .NET Framework 4.8 and compiles its own `SRO.PK2` archive classes, Blowfish implementation, and byte/file-stream helpers. Its `Program` scans `.pk2` files in the client directory, matches the file path to a PK2 by finding a folder segment matching the archive basename, then calls `Pk2Stream.AddFile()` for the relative path. `Pk2Stream` exposes archive operations such as `GetFile`, `GetFolder`, `AddFolder`, `AddFile`, `RemoveFile`, and `RemoveFolder`.

### 9.3.1 What to reuse conceptually

- Deterministic mapping from a staged asset path to its intended PK2 archive.
- Automated batch import rather than manually opening archives one by one.
- Command-line operation for repeatable build/release pipelines.
- `override-only` mode to prevent accidentally adding unexpected new paths during a controlled patch.
- An in-process PK2 library instead of requiring a separately installed GFX file-manager DLL.
- A clear developer workflow: stage files in the same folder hierarchy expected by the client, validate the mapping, then import into the correct archive.

This can become the basis of an **OpenVSRO Client Asset Pipeline** used by developers and the build/release system. It is not a runtime gameplay system and is not part of Live Action execution.

### 9.3.2 Required production improvements before adoption

Do not ship the utility unchanged. Audit and add:
1. **Dry-run manifest:** list every source file, destination PK2, internal path, action (add/replace/skip), old/new size, and content hash before writing.
2. **Explicit mapping:** maintain a version-controlled mapping manifest for `media.pk2`, `data.pk2`, `map.pk2`, and any other discovered archives. The directory-name heuristic is a convenience, not an authoritative mapping rule.
3. **Path safety:** reject `..`, rooted paths, alternate separator tricks, duplicate normalized paths, invalid names, and archive path collisions.
4. **Backup/rollback:** create a verified backup of every archive before mutation; never overwrite the only copy. Keep a transaction manifest so interrupted operations can be diagnosed and restored.
5. **Atomic workflow:** write to a temporary archive/copy, validate it, then replace the target only after successful close and verification. Never leave a partially modified production PK2 after an exception or power loss.
6. **Allocation correctness:** inspect how file replacement reallocates data, frees old extents, expands directory block chains, updates timestamps, and handles a larger replacement. Test fragmentation, zero-byte files, very large files, duplicate entries, and insufficient disk space.
7. **Integrity verification:** reopen the output archive, enumerate entries, read back every changed file, compare SHA-256 with the source, and run a client startup/load smoke test.
8. **Compatibility:** validate header/version/checksum, key handling, encrypted and unencrypted variants if applicable, filename encoding, path case behavior, and PK2 variants used by the exact 1.188 client.
9. **Security:** never store a production PK2 key in logs or source control; do not trust untrusted staged paths or archive metadata; use least-privilege file access.
10. **Operational usability:** structured logs, exit codes, progress, cancellation before commit, clear failure reports, and CI-friendly noninteractive mode.
11. **Concurrency:** lock the target archive during a write and reject simultaneous writers. Read-only inspection can use safe shared access.
12. **Testing:** maintain golden PK2 fixtures from the target client, round-trip tests, corruption tests, crash/recovery tests, and compatibility tests with the actual game client.

### 9.3.3 Important implementation concerns observed in source

The current program's PK2 selection depends on a folder segment matching the archive filename. This can misroute or skip files if the staging layout differs from the expected convention. The `--override-only` option checks that a file exists before replacement, but does not by itself guarantee a complete or safe patch.

The archive writer performs in-place writes and updates directory entries. Its allocation/free-space behavior and exception paths need a full audit before production use. A successful `AddFile()` return is not sufficient proof that the resulting archive is valid; reopen and read back all changed files. Preserve original archive backups and use a staged/atomic replacement strategy in the new pipeline.

The project targets .NET Framework 4.8. It may be useful as a standalone Windows developer utility, but do not assume its source/project settings fit the GameServer build or old VS2005 toolchain. Keep asset tooling isolated from the native server runtime. If integrating selected C# code, verify the applicable license and dependencies first; the repository README and inspected project files do not establish a clear license grant, so treat redistribution/copying as **license review required** until the repository's complete licensing status is verified.

## 9.4 Combined deliverable — OpenVSRO Reference & Asset Engineering Workbench

Build a developer-facing tool/workflow (not a replacement SMC and not a runtime injection tool) with these bounded capabilities:

### A. Reference Catalog
- Searchable packet catalog and source-handler cross-reference.
- Searchable file-format catalog and parser status.
- Version/build confidence labels and unresolved discrepancies.
- Lua/CScript API catalog with server/client authority labels.
- Provenance links to source documents and original files.

### B. PK2 Asset Pipeline
- Scan client directory and inventory every PK2.
- Read-only archive browser and path search.
- Import/replace staged assets using explicit mapping.
- Dry-run patch manifest and content hashes.
- Backup, staged write, validation, read-back, and rollback.
- Export a reproducible patch manifest for QA/release.
- No runtime modification of a running client; require client shutdown for archive writes unless proven safe by the target engine.

### C. Client/Server Contract Validation
- Compare packet documentation with OpenVSRO handler declarations and implementation.
- Generate serialization fixtures from verified schemas.
- Check that each Live Action has the necessary native server service and correct client-visible update messages.
- Check that every new client UI asset has a valid PK2 path, media text references, and supported client control lifecycle.
- Keep gameplay authority on the server; the tool must not fabricate server state.

## 9.5 Required agent audit sequence

Before implementation, the coding agent MUST:
1. Audit the complete `srodevs-docs` tree and inventory all pages, formats, packet definitions, Lua functions, CScript commands, and client topics. Record exact repository commit SHA and retrieval date.
2. Audit the complete `File2Pk2` tree, project file, all PK2 stream/archive classes, encryption helpers, utility classes, dependencies, license files, and repository history relevant to provenance.
3. Inventory the actual OpenVSRO source tree and identify existing PK2 readers/writers, reference-data loaders, packet serializers/handlers, UI/resource loaders, and build scripts. Do not create duplicate parsers without proving the existing one is inadequate.
4. Identify the exact vSRO 1.188 client build and its PK2 set. Hash source archives and preserve untouched backups.
5. Build a compatibility matrix: documented structure vs actual target asset; documented packet vs source handler/capture; script API vs actual runtime; File2Pk2 archive behavior vs target PK2 fixtures.
6. Resolve contradictions and unknowns with binary fixtures, source inspection, and controlled client/server tests. Mark unresolved items explicitly.
7. Produce the File Format Catalog, Packet Contract Matrix, Script API Catalog, PK2 Asset Mapping Manifest, and test plan before modifying production files.
8. Only then implement missing parsers, validation tools, or the asset pipeline. Keep every change isolated, testable, reversible, and compatible with the existing architecture.

## 9.6 Dependency and Feature Matrix additions

Add these categories to the existing Dependency Matrix where applicable:

| Area | New dependency / artifact | Purpose | Runtime or build-time | Safety classification |
|---|---|---|---|---|
| Client Assets | PK2 archive reader/writer | Inspect and stage client resources | Build-time/developer tool | Build-time only; archive backup and validation required |
| Client UI | `.2dt`, media text, icon/texture/effect assets | Original client UI and menu integration | Client load-time | Requires exact client compatibility testing |
| World Navigation | `.nvm`, map/region/object/terrain files | Navigation, collision, world geometry | Server runtime data after validated load | Safe reload only if ownership/cache invalidation is implemented; otherwise restart |
| Protocol | Verified packet schemas | Client/server request and update contracts | Runtime serialization | Native handlers only; no arbitrary injection |
| Gameplay Scripts | Lua/CScript APIs and script assets | NPC, quest, event, and presentation behavior | Server/client according to verified API | Server validates all authoritative effects |
| Reference Data | PK2-contained reference tables | Item, skill, quest, object, map, text definitions | Load-time/runtime cache | Safe reload or restart depending on dependency graph |
| QA/Release | Patch manifest, hashes, golden fixtures | Reproducible asset releases | CI/build-time | Required before production deployment |

For every feature that uses any of these dependencies, add: exact source file/class, archive path, format version, server/client ownership, packet contracts, SQL/SP/trigger dependencies if any, test fixtures, rollback strategy, and reload/restart classification.

## 9.7 Acceptance tests

### Documentation and protocol
- Every packet used by a feature is mapped to a real OpenVSRO handler and validated against the exact client build.
- No undocumented payload is assumed correct without a captured or source-backed fixture.
- Packet stream parsing handles partial reads, multiple packets in one receive, bounds checks, malformed payloads, and disconnect/error behavior in the native networking layer.
- Server authoritative actions produce all required state updates for connected clients without using a proxy or injected client code.

### Navigation and formats
- Parsers reject malformed/truncated/oversized files safely.
- Golden fixtures verify offsets, counts, endianness, string encoding, and version handling.
- `.nvm` tests cover blocked/walkable cells, region boundaries, edge directionality, heights, dungeon data, and invalid indices.
- Navigation tests verify that server AI does not walk through blocked geometry and that region transitions match the target world.

### PK2 asset pipeline
- Dry-run output matches the explicit archive mapping manifest.
- Every modified archive has a restorable backup and a transaction manifest.
- Reopen/read-back hash matches every staged input file.
- Existing unrelated archive entries remain readable and byte-identical at the logical file-content level.
- Invalid paths, wrong keys, corrupt headers, disk-full errors, duplicate paths, interrupted writes, and concurrent writers fail safely.
- The original client starts and loads each changed asset; a clean untouched client remains available for comparison.

### Governance
- No PK2 write is performed against the only production copy.
- No client process memory patching, DLL injection, overlay, or runtime asset hot-patching is introduced.
- No packet proxy, clientless network bot, or arbitrary packet injection is introduced.
- No client-only script is trusted to grant items, gold, EXP, or quest completion.
- All copied code passes license/provenance review; where licensing is unclear, implement independently from documented behavior instead of copying source.

## 9.8 Reference links and provenance register

### SRO Developing Docs
- Repository: https://github.com/JellyBitz/srodevs-docs
- GitBook: https://srodevs.gitbook.io/docs
- Repository overview: https://github.com/JellyBitz/srodevs-docs/blob/master/README.md
- Contents index: https://github.com/JellyBitz/srodevs-docs/blob/master/SUMMARY.md
- File format index: https://github.com/JellyBitz/srodevs-docs/blob/master/file-formats/README.md
- PK2 structure: https://github.com/JellyBitz/srodevs-docs/blob/master/file-formats/pack-file.md
- Navigation mesh format: https://github.com/JellyBitz/srodevs-docs/blob/master/file-formats/jmxvnvm.md
- Packet index: https://github.com/JellyBitz/srodevs-docs/blob/master/packets/README.md
- Agent movement request: https://github.com/JellyBitz/srodevs-docs/blob/master/packets/agent/agent_entity_movement_req.md
- Skill cast response: https://github.com/JellyBitz/srodevs-docs/blob/master/packets/agent/agent_entity_skill_cast_begin.md
- Client security guide (educational reference only): https://github.com/JellyBitz/srodevs-docs/blob/master/client/a-guide-to-silkroads-security.md
- Lua reference: https://github.com/JellyBitz/srodevs-docs/blob/master/lua.md
- CScript reference: https://github.com/JellyBitz/srodevs-docs/blob/master/cscript.md

### File2Pk2
- Repository: https://github.com/JellyBitz/File2Pk2
- README and usage: https://github.com/JellyBitz/File2Pk2/blob/master/README.md
- CLI/import workflow: https://github.com/JellyBitz/File2Pk2/blob/master/File2Pk2/Program.cs
- PK2 stream implementation: https://github.com/JellyBitz/File2Pk2/blob/master/File2Pk2/SRO.PK2/Pk2Stream.cs
- Project/dependency definition: https://github.com/JellyBitz/File2Pk2/blob/master/File2Pk2/File2Pk2.csproj

**Final instruction to the implementation agent:** Use SRO Developing Docs as a versioned technical reference for original Silkroad formats, packet contracts, scripts, and client behavior. Use File2Pk2 as a reference for a reproducible PK2 asset-import pipeline. Validate every relevant fact against the actual OpenVSRO vSRO 1.188 source, exact original client build, real PK2 archives, and test fixtures. Keep packet handling native, gameplay authoritative on GameServer, original client UI/assets intact, and PK2 writes offline, backed up, staged, validated, and reversible. Do not introduce injection, proxying, arbitrary packet injection, or a replacement client/server/database stack.

---

# PART 10 — REPOSITORY-SPECIFIC EXECUTION CONTRACT: MEYOTEN24 OPENVSRO

## 10.1 Authority and baseline

Target repository: https://github.com/meyoten24-dotcom/OpenVSRO
Default branch observed: `master`. Initial reference snapshot: `47fe999f7e005a5ecfa2508ed51416668094a131` (2026-12-27). Resolve the current HEAD before work; this snapshot is not a claim about future commits. This is the user's connected repository. The target is vSRO 1.188, not 1.274. Earlier external repositories are research references, not replacement project bases. This section specializes the previous parts to this repository; where an earlier suggestion conflicts with the native architecture or this contract, follow this section and record the conflict.

The user wants the coding agent to work on this repository and publish its completed changes to GitHub. Do not claim changes were made merely because this specification exists. Inspect current branch, working tree, permissions and remote first; use a feature branch and PR unless the user explicitly authorizes direct changes to master. Never force push or overwrite unrelated work. Do not commit credentials, private database contents, production keys or local build outputs.

## 10.2 Existing repository structure and build

The repository README describes a C++20 x64 rewrite built with Visual Studio 2026 / MSVC v145, Ninja and `targets.py`, with generated IDE projects. It is not the older VS2005-only source tree. Check actual current build documentation and tool availability before choosing a toolchain. Relevant roots include `JMX_Library/`, `JMX_ServerFramework/`, `JMX_CommonServers/`, `SilkroadOnline/`, `Common/`, `Platform/`, `sql/`, `docs/`, `tests/`, `tools/`, `ide/`, `targets.py`, `build.cmd`, and `OpenVSRO.sln`. The root contains `SRO_VT_ACCOUNT.bak`, `SRO_VT_LOG.bak`, and `SRO_VT_SHARD.zip`; inspect safely in an isolated environment, never assume a live DB or upload extracted account data.

Use the current source tree and build system, not guessed classes or external SMC. `docs/PORTING_RULES.md`, `docs/MODERNIZE.md`, `docs/INSTALL.md`, `docs/native-intelligence/` and `docs/HANDOVER_client_port.md` are mandatory reading. Audit existing local modifications and current status before editing. Keep `targets.py` and generated `ide/*.vcxproj*` synchronized using repository tooling. Preserve native ABI, wire layouts and version-specific behavior. Follow x64 pointer discipline, real pooled types, and `BS_WIRE_ASSERT` for appropriate wire/DB structures; do not assert original 32-bit object sizes as x64 sizes.

## 10.3 Existing audit and SMC: verify, do not reinvent

`docs/native-intelligence/00-AUDIT-STATUS.md` reports a completed static audit and native SMC redesign, but Windows compilation and live SQL/farm tests are explicitly blocked. It reports 5,217 files at its recorded audit snapshot, 461 named opcodes, 114 RefRecords tables, 59 InstanceRecords tables, 123+ stored procedures and 16 native SMC plugins. These are report claims, not independently verified runtime results. Reconcile the current HEAD and report dates; some audit filenames referenced in the status report differ from files in the current tree. Do not treat a report as proof of successful runtime execution.

The native SMC is `JMX_CommonServers/Tools/ServiceManager/SMC/`, not `silkroad-smc`. Its redesign report is `docs/native-intelligence/31-SMC-REDESIGN-AND-IMPLEMENTATION-REPORT.md`. Existing new modules are `SMTheme`, `SMAuditLog`, `SMNavSidebar`, `SMDashboardView`, with changes in `FrameWindow`, `LogWindow`, `SMProcess`, `SMC.rc`, `resource.h` and build files. Reported features include native Win32 dark operations shell, sidebar, eight live pages, permission checks, audit export and fallback replies. Verify actual code and UI on Windows; extend rather than replace it. Preserve `ISMPlugin`, `ISMNet`, `ISMServerArchitecture`, `sSMCSetting` and plugin compatibility; inspect real framework definitions before changes. Do not introduce a separate desktop app as the primary SMC.

Read the actual files in `docs/native-intelligence/` (including `00-AUDIT-STATUS.md`, `25-FEATURE-CATALOG.md`, `26-DEPENDENCY-MATRIX.md`, `27-SMC-INTEGRATION-MATRIX.md`, `30-LIVE-CONFIGURATION-CAPABILITIES.md`, `31-SMC-REDESIGN-AND-IMPLEMENTATION-REPORT.md`, `32-UNKNOWN-AND-BLOCKED.md`, `33-IMPLEMENTATION-GUIDELINES.md` where present). Enumerate actual filenames first; older reports reference renamed files. Review `inventory/`, `database/`, `flows/`, `features/`, `matrices/`, `server/`, `client/`, `smc/`, `systems/`. Preserve the prior audit and append corrections with evidence.

## 10.4 Native integration rules

Implement new paid-filter-style functionality in the existing native server, database, client and SMC architecture. Use existing services and command routing, not a parallel fake game server, packet proxy, injected DLL, external SMC, direct memory patch or clientless network bot. Preserve existing GM commands and native permission checks. Native client UI must use original client UI/resource systems and version-compatible assets, with server-authoritative validation. Diagnose existing side-icon crash from actual source/build and runtime evidence before extending menus; do not claim a fix from static analysis alone.

For every feature trace SMC UI -> authorized command -> native service/owning server -> game-thread execution -> persistence -> response/refresh. Reuse existing routing where appropriate; document new protocol messages, version compatibility, authorization, validation, audit and failure behavior. Avoid exposing arbitrary SQL or raw packet execution as an admin feature. Treat live config edits as live only where runtime support is proven. Classify each as LIVE_SAFE, LIVE_VALIDATED, RELOAD_REQUIRED, RESTART_REQUIRED, UNSUPPORTED or REQUIRES_IMPLEMENTATION. Reference tables boot-cached in CReferenceData may need restart; do not promise live updates by changing SQL alone.

## 10.5 Feature priorities and scope

First reconcile the existing catalog and matrices with the actual code, SQL backups and native SMC. Then implement a vertical slice of the native AI character runtime, followed by combat, navigation and progression; offline AutoBot; parties, companions, mercenaries, economy/jobs; then complete paid-filter features, native SMC management and client UI. Maintain the full previous Master Specification feature list, marking each as implemented, partial, missing, blocked or not applicable with evidence. Target 150–250 concrete features, not a count of labels. Do not reimplement existing systems simply because a reference project has a similar name.

Offline AI characters must be server-owned and continue without a client or PC, use authoritative native gameplay services, respect world ownership and normal gameplay rules, persist safely and reconnect without duplication. No SQL-only progress hacks, network client emulation, fake sessions or client injection. Define lifecycle, ownership, tick budgets, persistence, recovery, concurrency and reconnect tests before expanding to combat/navigation/progression. Use original source and permitted reference material; review licensing before copying code from external repositories.

## 10.6 Database and asset workflow

Inventory actual SQL Server databases, backups, tables, procedures, triggers, views, constraints, jobs and source ODBC calls. Distinguish SRO_VT_ACCOUNT, SRO_VT_SHARD and SRO_VT_LOG from other DBs discovered. Restore backups only to isolated audit/test databases with user authorization; do not mutate live databases. Record schema, compatibility level, migration order, idempotency, rollback and tests. Do not assume a procedure exists because it is called in source. SQL and assets may contain sensitive data; keep them out of reports and commits.

For PK2/media changes, use version-controlled manifests and offline staged, backed-up, validated writes with rollback and read-back verification. Check actual 1.188 resources and client loading behavior. Do not commit proprietary game assets or production keys. Document required local assets and how to reproduce builds without redistributing them.

## 10.7 Execution and evidence gates

1. Record current HEAD, branch, dirty files, toolchain, available DB and runtime environment. Read current AGENTS.md if present and reconcile with this specification.
2. Audit existing reports and source; produce a delta from the recorded snapshot. Keep all prior reports, distinguish static claims from runtime verification.
3. Build Feature Catalog, Dependency Matrix and native SMC integration matrix: feature ID, status, source files/classes/methods, DB objects, packets, UI, permissions, audit, scheduler, automation, runtime/reload requirements, tests and blockers.
4. Implement in small coherent slices. Each must include actual server logic, persistence, native SMC controls where applicable, validation, permissions, audit, errors and tests. No placeholders, mock success or unconnected buttons.
5. Run available static checks and tests; use the repo's documented Windows build (`build.cmd smc_all`, `build.cmd WIRE_CHECK=1`, `build.cmd NO_UI=1 servers gameserver gfxfilemanager`, as applicable) and relevant `tools/check_packets.py`, `tools/check_layouts.py`, `tools/check_imports.py`, `tools/check_reinvention.py`, `tests/run_servers.py` after checking their current usage. Run live SQL/farm tests only in authorized isolated environment. Record exact commands, results, toolchain, commit and blockers. Never mark blocked Windows or live SQL tests as passed.
6. Update docs/native-intelligence/00-AUDIT-STATUS.md, feature and dependency matrices, SMC integration matrix, relevant domain docs, and a per-change report with actual files, tests, migrations, compatibility and remaining work. Keep statuses honest. If existing numbering differs, update the real current files rather than creating parallel conflicting catalogs.
7. Commit only intended changes to a feature branch, push to the connected GitHub repository and open a PR with a summary, test evidence, blockers and rollback plan. Do not merge or deploy to production without user authorization. Report branch, commit SHA, PR URL, changed files, tests and outstanding tasks. If push access or build environment is unavailable, report the blocker instead of claiming completion.

## 10.8 Definition of done

A feature is complete only when the native code path is wired end-to-end, authorized, validated, observable, persisted as needed, exposed through native SMC/client where required, tested and documented. Static inspection alone is not runtime verification. A feature that requires a restart must say so. A blocked test remains blocked. The agent must leave a resumable handover in the repository, including next task, current branch/commit and test commands.

## 10.9 Reference snapshot

- https://github.com/meyoten24-dotcom/OpenVSRO/tree/47fe999f7e005a5ecfa2508ed51416668094a131
- https://github.com/meyoten24-dotcom/OpenVSRO/blob/47fe999f7e005a5ecfa2508ed51416668094a131/README.md
- https://github.com/meyoten24-dotcom/OpenVSRO/blob/47fe999f7e005a5ecfa2508ed51416668094a131/docs/native-intelligence/00-AUDIT-STATUS.md
- https://github.com/meyoten24-dotcom/OpenVSRO/blob/47fe999f7e005a5ecfa2508ed51416668094a131/docs/native-intelligence/31-SMC-REDESIGN-AND-IMPLEMENTATION-REPORT.md
- https://github.com/meyoten24-dotcom/OpenVSRO/blob/47fe999f7e005a5ecfa2508ed51416668094a131/docs/PORTING_RULES.md

# PART 11 — Mandatory feature delivery, client assets, SQL, tests and final release

This part is mandatory for every feature added to https://github.com/meyoten24-dotcom/OpenVSRO (target vSRO 1.188). It extends the preceding specification. Work in the actual repository; do not merely describe implementation. Audit the current branch and existing formats before changing anything.

## 11.1 Definition of done: vertical feature slices

For every feature in the catalog, implement the applicable complete stack: native server runtime, persistence, native SMC management, client UI and resources, live configuration, permissions, audit, tests, documentation and release packaging. Explicitly mark genuinely inapplicable layers with a reason; do not invent unnecessary UI or database objects. No placeholders, fake success responses, unimplemented handlers, TODO-only scripts, or claims of completion based on static inspection alone.

Maintain docs/native-intelligence/FEATURE-DELIVERY-MATRIX.md with one row per feature: ID, name, source files, server runtime, protocol, SMC, client UI, media text, DDJ, SQL tables, SPs, triggers, permissions, live reload, tests, documentation, status, blockers. Use explicit PASS/FAIL/BLOCKED/NOT APPLICABLE and evidence links. Update after each slice. A feature is not complete until all applicable layers pass.

## 11.2 Native client UI and resources

Use the actual OpenVSRO native client and its existing Silkroad 1.188 UI architecture, not external DevKit overlays, injection, a separate client, or a web mockup. Inspect existing widgets, layout loading, resource conventions, localization and event routing. Implement actual windows, menus, side icons, buttons, tooltips, state display, validation, error feedback, pagination where needed, and server-authoritative actions. Follow the existing UI lifecycle, memory ownership and resolution scaling. Ensure closing/reopening, reconnect, relog, repeated clicks and disabled features do not crash or duplicate actions.

For every player-facing feature, provide the actual client source changes and all necessary UI resources. Identify the real media.pk2 text resource paths and formats from the repository/client assets; add localized text keys in the correct encoding and language files, without overwriting unrelated keys. Supply the required UI layout files, icons/textures and DDJ assets where applicable, with correct names, dimensions, compression, alpha and references based on existing examples. Validate resource references, key uniqueness, loadability and visual appearance in the actual client. Use original or appropriately licensed assets; document provenance. Do not pretend a PNG renamed to .ddj is a valid DDJ.

If assets are packed, provide reproducible unpack/edit/repack steps and a staged patch or asset bundle, preserving unrelated content. Use existing repository tools and documented formats; if tools or source assets are missing, mark the asset step BLOCKED and document exactly what is required. Do not commit proprietary full client packs or redistribute third-party assets without rights. Deliver a per-feature asset manifest with source path, destination inside pack, format, localization keys, checksum and build procedure. Provide preview screenshots from real client tests when available; do not fabricate screenshots.

## 11.3 SQL delivery per feature

Inspect the actual 1.188 schema and existing SQL scripts/backups first. Respect the actual database names and ownership in this repository; never assume a different version's schema. Place versioned SQL files under a clearly organized sql/ feature migration directory consistent with existing conventions. Each feature must include applicable tables, keys, indexes, constraints, default configuration/seed rows, stored procedures, triggers, permissions, and migration scripts. Include SQL dependencies, schema version, database target, execution order and compatibility notes. Avoid triggers when unnecessary; when required, implement set-based multi-row-safe logic, recursion protection, transaction correctness and documented side effects.

Use additive, idempotent migrations where feasible; test fresh install and rerun. Do not silently alter production data or restore over live databases. Provide preflight checks, backup instructions, rollback or documented forward-recovery for irreversible changes, and a dry-run/test database workflow. Use parameterized calls and least-privilege permissions; validate authorization and inputs server-side. Never put secrets in scripts. SQL Server version compatibility must be verified against the project's actual target. Do not claim scripts executed if only parsed.

## 11.4 SMC and live configuration

Use the native SMC under JMX_CommonServers/Tools/ServiceManager/SMC/ and its existing plugin ABI and UI framework. Extend existing panels instead of building a parallel manager. For each applicable feature provide enable/disable, configuration editing, validation, live apply/reload, runtime status, permissions, audit trail and clear failure feedback. Distinguish live-reloadable settings from restart-required settings; never label a DB write as live apply unless the running server confirms the change. Include safe defaults, atomic updates, version/conflict handling, rollback on invalid configuration, and disabled-state behavior. Do not expose privileged commands to ordinary players.

## 11.5 Testing requirements

Create automated tests where practical and a reproducible manual acceptance checklist for every feature. Cover positive and negative cases, permission denial, invalid input, disabled state, restart persistence, live reload, concurrency, duplicate requests, disconnect/reconnect, failure recovery and audit logging. Add protocol serialization and compatibility tests for client/server changes; validate malformed packets and bounds. For SQL test fresh install, rerun, constraints, SPs, multi-row triggers, transaction rollback and representative data. For UI test real client launch, resource loading, text rendering, DDJ display, interactions, resizing, localization and no client crash. For AI runtime test server-authoritative offline lifecycle, combat, navigation and persistence, with no dependency on a fake client or proxy.

Run the actual repository build and test commands discovered from build.cmd, targets.py, solution and CI configuration. Record exact commands, environment, exit codes, test counts and logs in docs/native-intelligence/TEST-REPORT.md. Run relevant unit/integration tests, clean build and regression tests. If Windows/MSVC, SQL Server, client assets or live game environment are unavailable, run available checks and mark remaining tests BLOCKED with exact reproduction commands and prerequisites. Never report unrun tests as passed. Do not declare release-ready while mandatory acceptance tests remain blocked or failing.

## 11.6 Release package and guidelines

Create a versioned release folder under releases/ or the existing project convention, containing only redistributable build outputs and deployment materials. Include version/commit manifest, build instructions, release notes, installation and upgrade steps, SQL migration order, client patch manifest and permitted media assets, configuration examples without secrets, compatibility matrix, rollback instructions, known issues, test report and checksums. Include binaries only if actually built and permitted by repository policy; otherwise label source-only or build-blocked, not a production binary release. Do not commit huge proprietary packs, backups, credentials or generated files contrary to .gitignore. Document how to build and deploy them locally.

Write developer and operator guidelines: architecture, adding a feature, native SMC plugin registration, client UI and media/DDJ pipeline, SQL migration conventions, live config semantics, permissions, tests, deployment, troubleshooting and rollback. Update root README and AGENTS.md or existing equivalent with links, respecting existing instructions. Keep reports and feature matrix in sync with actual code.

## 11.7 GitHub delivery

Work on a dedicated feature branch from the current repository default branch. Inspect existing changes before modifying files; do not overwrite unrelated work. Commit coherent implementation, tests, assets and docs. Push the branch to the connected repository and open a pull request with feature matrix, test evidence, migration and release instructions, known limitations and rollback plan. If permissions prevent push or PR creation, report the exact blocker and provide branch/commit information; never claim a push occurred without confirmation. Do not merge to the default branch, publish a public release, deploy to production, or modify live databases without explicit authorization. Prepare the release artifacts and release notes in the branch for review; if explicitly authorized to publish, use a versioned tag and release matching the tested commit.

## 11.8 Final acceptance report

At completion, list implemented features, exact changed paths, migrations, client media and DDJ assets, SMC panels, tests passed/failed/blocked, build artifacts, release version and commit, branch and PR URL, deployment steps and remaining work. Clearly distinguish implemented, built, tested and released. If the entire catalog cannot be completed in one run, commit a working tested increment, update the matrix and handover with the next exact task, and do not mark the full project complete.

---

**Repository progress links (2026-12-27; not a change to the requirements):**
[Handover](docs/native-intelligence/phase0/HANDOVER.md) |
[Delivery matrix](docs/native-intelligence/FEATURE-DELIVERY-MATRIX.md) |
[Test report](docs/native-intelligence/TEST-REPORT.md) |
[Source-only review](releases/1.188-phase0.1/README.md).
