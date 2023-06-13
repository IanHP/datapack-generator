


def make_load(data, pages):
    """Creates a list of strings that will become load.mcfunction
    """
    ind = "\\data\\minecraft\\functions\\load.mcfunction"
    pages[ind] = []

    pages[ind].append("scoreboard objectives add Rand dummy\nscoreboard objectives add Join dummy")
    
    if data["state_item"] == "Include Items" or data["state_item"] == "Include Both":
        pages[ind].append("\nscoreboard objectives add Main dummy")

    pages[ind].append("\nscoreboard objectives add Carrot used:carrot_on_a_stick\nscoreboard objectives add Villager custom:talked_to_villager\nscoreboard objectives add Snowball used:snowball\nscoreboard objectives add Sneak custom:sneak_time")

                      
    pages[ind].append("\n\n\n##EVERY GAMERULE (almost) MAKE SURE TO EDIT TO NEEDS")

    if len(data["doImmediateRespawn"]) > 0:
        pages[ind].append("gamerule announceAdvancements true")
    else:
        pages[ind].append("gamerule announceAdvancements false")
 
    pages[ind].append("gamerule commandBlockOutput false\ngamerule disableElytraMovementCheck false\ngamerule disableRaids true")

    if len(data["doDaylightCycle"]) > 0:
        pages[ind].append("gamerule doDaylightCycle true")
    else:
        pages[ind].append("gamerule doDaylightCycle false")

    if len(data["doEntityDrops"]) > 0:
        pages[ind].append("gamerule doEntityDrops true")
    else:
        pages[ind].append("gamerule doEntityDrops false")

    pages[ind].append("gamerule doFireTick false")

    if len(data["doImmediateRespawn"]) > 0:
        pages[ind].append("gamerule doImmediateRespawn true")
    else:
        pages[ind].append("gamerule doImmediateRespawn false")  

    pages[ind].append("gamerule doInsomnia false\ngamerule doLimitedCrafting false\ngamerule doMobLoot false")

    if len(data["doMobSpawning"]) > 0:
        pages[ind].append("gamerule doMobSpawning true")
    else:
        pages[ind].append("gamerule doMobSpawning false")  

    pages[ind].append("gamerule doPatrolSpawning false")

    if len(data["doTileDrops"]) > 0:
        pages[ind].append("gamerule doTileDrops true")
    else:
        pages[ind].append("gamerule doTileDrops false")  
    
    pages[ind].append("gamerule doTraderSpawning false")

    if len(data["doWeatherCycle"]) > 0:
        pages[ind].append("gamerule doWeatherCycle true")
    else:
        pages[ind].append("gamerule doWeatherCycle false")    
    
    pages[ind].append("gamerule drowningDamage true\ngamerule fallDamage true\ngamerule fallDamage true\ngamerule forgiveDeadPlayers true\ngamerule freezeDamage true")
  
    if len(data["keepInventory"]) > 0:
        pages[ind].append("gamerule keepInventory true")
    else:
        pages[ind].append("gamerule keepInventory false")   
    
    pages[ind].append("gamerule logAdminCommands false")

    if len(data["mobGriefing"]) > 0:
        pages[ind].append("gamerule mobGriefing true")
    else:
        pages[ind].append("gamerule mobGriefing false") 
    
    if len(data["naturalRegeneration"]) > 0:
        pages[ind].append("gamerule naturalRegeneration true")
    else:
        pages[ind].append("gamerule naturalRegeneration false")   
 
    pages[ind].append("gamerule playersSleepingPercentage 110")

    pages[ind].append(f"gamerule randomTickSpeed {data['randomTickSpeed']}")

    pages[ind].append("gamerule sendCommandFeedback false")

    if len(data["showDeathMessages"]) > 0:
        pages[ind].append("gamerule showDeathMessages true")
    else:
        pages[ind].append("gamerule showDeathMessages false")    

    pages[ind].append("gamerule reducedDebugInfo false")

    pages[ind].append(f"gamerule spawnRadius {data['spawnRadius']}")

    pages[ind].append("gamerule spectatorsGenerateChunks true\ngamerule universalAnger false")




    return pages