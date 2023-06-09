#join code
scoreboard players add @a Join 0
execute as @a[scores={Join=0}] run function main:join
scoreboard players reset * Join
scoreboard players set @a Join 1