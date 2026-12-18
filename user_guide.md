## Introduction
This generator can create a commission template automatically with a huge number of settings intended to skip often repetitive and slow parts of the commissions process.

**To Start:**
Run run_generator.cmd, and the GUI should immediately pop up!

## Initial Page
This page has a lot of general settings, and settings for which pages will show up afterwards.

**DP Name:** This will change the name of the datapack (and resource pack if enabled). You should NOT include any _dp / _rp, since that will be auto added at the end.

**Gamerules:** These are gamerules that are commonly edited in commissions (first section being more common than the second). 
Gamerule Entry Types:
- If checked it will be true, if not it will be false. 
- If there is an entry box, you must enter an integer (ex: 1, 2, 100)

**State and Items:** This determines whether the state generator, the item generator, both, or neither will be brought up. Both generators are explained in detail in their section

**Resource Pack:** If this is enabled, a resource pack base will be created. The option to have custom textures for certain items will also be unlocked in the item section.


## State Generator Page
A state is a part of the games code where certain things happen / certain code is run. If in a commission that code running needs to change, that means there are multiple states.

**Number of States:** This is the number of different states there will be in this commission. 

**This Section Results In:**
- Initialization of a Main scoreboard that holds which state is currently active.
- Each state will be included with it’s score in the main function (state 1 runs when score = 1)
- A start function that will setup the first state.
  - Any code that is meant to run before states begin, must be added manually.
- A book function that will give a book that can start the states.
- An end function that will run after the last state completes.
- **st_start:** functions with integer names, that when run will initialize that state. Sets the main scoreboard and can reset/set up any other data necessary for that state.
- **st_dur:** functions with integer names, that holds all the code run during that state. Connected to the code in the main function.

## Item Generator Page
An item is something the player holds / uses and requires outside code to be obtained and/or used.

**Item Type:** Whether the items are locked to a specific hotbar slot. Unlocked means they can be anywhere in the inventory and gained in any way, locked means they are in 1 slot and must be gained through a specific command.

**Unlocked Item Type:** (Only appears if unlocked item setting is selected) Whether the items are /given to a player or /summoned.

**Number of Items:** The number of different items in this commission

**This Section Results In:**
- Each item’s during function included in the main function. For locked, it will only run on a player if they are known to have it. Also includes a place for global item code (or code that is not connected to a player.)
- **it_dur:** the code that gives an item it’s functionality. Runs from the code in main. Includes a section that detects whether the player is holding the item.
- **it_give:** Code that gives / initializes / summons the item. Whatever it is, it allows players to have the item.
  - For locked items, the /item command is not here, and includes a place to setup any data necessary for having.
  - For unlocked, it is just the /give or /summon command.
- **it_disp:** The code that puts the item in the players inventory for locked. Is run by both dur and give.

## Each Item Generation
Allows user to customize each specific item.

**Item Type:** A type of item in Minecraft. If it is not a real item, it will not crash, but the DP won’t work.

**State Linked:** Which state gives the player this item on start. If there is no state, keep it as 0.

**Custom Texture:** (Only appears if RP is enabled) Whether this item will have a unique texture. Creates a working model file and copies that item’s normal texture (meant to be replaced) into the RP.

**Item Name:** The name of the item.

**Name Color:** The color of the name.

**Item Lore:** The lore included. Will be split into multiple lines if too long automatically, so do not enter. Will be colored gray.

NOTE: If necessary, you can go back to a previous item, however all data from the current and previous item will be wiped. 
