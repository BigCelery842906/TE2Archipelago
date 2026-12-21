from __future__ import annotations
from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification
from Options import OptionError

if TYPE_CHECKING:
    from .world import TheEscapists2World


ITEM_NAME_TO_ID = {
    # --- PROGRESSION ITEMS
    "Blueprint: Fake Audio Equipment": 1,

    "Blueprint: Pretend Carrot": 3,
    "Blueprint: Grappling Hook": 4,
    "Blueprint: Complete Crossbow": 5,
    "Blueprint: Makeshift Rocket Thruster": 6,
    "Blueprint: Makeshift Ladder": 7,
    "Blueprint: Fishing Rod": 52,
    "Blueprint: Cake": 53, #NOT CURRENTLY IMPLEMENTED DUE TO USE IN FAVOURS (REF WIKI)
    "Blueprint: Breathable Trash Bag": 8,
    "Blueprint: Bed Dummy": 9,
    "Blueprint: Guard Outfit": 10,
    "Blueprint: Security Pass": 11,
    "Blueprint: Plastic Red Key": 12,
    "Blueprint: Plastic Cyan Key": 13,
    "Blueprint: Key Mould Red": 14,
    "Blueprint: Key Mould Cyan": 15,
    "Blueprint: Makeshift Harness": 16,
    "Blueprint: Parachute": 17,
    "Blueprint: Lightweight Cutters": 18,
    "Blueprint: Contraband Pouch": 39,
    "Blueprint: Makeshift Breathing Apparatus": 54,
    "Blueprint: Energy Module": 55,
    "Blueprint: Plastic Green Key": 56,
    "Blueprint: Key Mould Green": 57,

    # --- PRISON UNLOCKS
    "Center Perks 2.0 Prison Unlock": 19,
    "Rattlesnake Springs Prison Unlock": 20,
    "K.A.P.O.W Camp Prison Unlock": 21,
    "H.M.P. Offshore Prison Unlock": 22,
    "Fort Tundra Prison Unlock": 23,
    "Area 17 Prison Unlock": 24,
    "U.S.S. Anomaly Prison Unlock": 25,
    "Cougar Creek Railroad Prison Unlock": 26,
    "H.M.S. Orca Prison Unlock": 27,
    "Air Force Con Prison Unlock": 28,


    # --- USEFUL ITEMS
    "Blueprint: Multitool": 29,
    "Blueprint: Tool Handle": 30,
    "Blueprint: Flimsy Pickaxe": 31,
    "Blueprint: Lightweight Pickaxe": 32,
    "Blueprint: Sturdy Pickaxe": 33,
    "Blueprint: Flimsy Cutters": 34,
    "Blueprint: Sturdy Cutters": 35,
    "Blueprint: Flimsy Shovel": 36,
    "Blueprint: Lightweight Shovel": 37,
    "Blueprint: Sturdy Shovel": 38,
    "Blueprint: Super Whip": 47,

    "Blueprint: Durable Contraband Pouch": 40,
    "Blueprint: Fake Wall Block": 41,
    "Blueprint: Fake Vent Cover": 42,
    "Blueprint: Sheet Rope": 43,
    "Blueprint: Timber Brace": 44,
    "Blueprint: Super Metal Baton": 45,
    "Blueprint: Super Knuckle Duster": 46,

    "Blueprint: Makeshift Stungun": 48,
    #"Blueprint: Gun Maker Kit": 49, #NOT NEEDED UNTIL MULTIPLAYER
    #"Blueprint: Moulded Gun": 50, #NOT NEEDED UNTIL MULTIPLAYER
    #"Blueprint: Fake Gun": 51, #NOT NEEDED UNTIL MULTIPLAYER

    # --- PROGRESSIVE STATS - Start at 235
    "Progressive Strength": 235,
    "Progressive Stamina": 236,
    "Progressive Intellect": 237,

    "Center Perks 2.0 - Progressive Strength": 1001,
    "Center Perks 2.0 - Progressive Stamina": 1002,
    "Center Perks 2.0 - Progressive Intellect": 1003,

    "Rattlesnake Springs - Progressive Strength": 2001,
    "Rattlesnake Springs - Progressive Stamina": 2002,
    "Rattlesnake Springs - Progressive Intellect": 2003,

    "K.A.P.O.W Camp - Progressive Strength": 3001,
    "K.A.P.O.W Camp - Progressive Stamina": 3002,
    "K.A.P.O.W Camp - Progressive Intellect": 3003,

    "H.M.P. Offshore - Progressive Strength": 4001,
    "H.M.P. Offshore - Progressive Stamina": 4002,
    "H.M.P. Offshore - Progressive Intellect": 4003,

    "Fort Tundra - Progressive Strength": 5001,
    "Fort Tundra - Progressive Stamina": 5002,
    "Fort Tundra - Progressive Intellect": 5003,

    "Area 17 - Progressive Strength": 6001,
    "Area 17 - Progressive Stamina": 6002,
    "Area 17 - Progressive Intellect": 6003,

    "U.S.S. Anomaly - Progressive Strength": 7001,
    "U.S.S. Anomaly - Progressive Stamina": 7002,
    "U.S.S. Anomaly - Progressive Intellect": 7003,

    "H.M.S. Orca - Progressive Intellect": 9003,


    # --- TRAPS - Starting from 240
    "Max Heat Trap": 240,
    "Cell Search Trap": 241,
    "Lockdown Trap": 242,
    "Butterfingers Trap": 243,
    # "Contraband Purge Trap": 244,

    # --- FILLER/JUNK - Starting from 250
    "Soap": 250,
    "Comb": 251,
    "Toothpaste": 252,
    "Toothbrush": 253,
    "Roll Of Toilet Paper": 254,
    "Soil": 255,
    "Sock": 256,
    "Magazine": 257,
    "Book": 258,

    "Foil": 260,

    "Pair Of Rubber Gloves": 262,

    "Nail Polish": 264,
    "Mug": 265,
    "Plastic Spoon": 266,
    "Plastic Fork": 267,
    "Plastic Knife": 268,
    "Tea Bag": 269,
    "Lump Of Sugar": 270,
    "Bottle Of Milk": 271,
    "Cookie": 272,


    "Fine Art Brush": 275,
    "Tube Of Art Paints": 276,
    "Bed Sheet": 277,
    "Pillow": 278,
    "Pillow Case": 279,
    "Inmate Outfit": 280,
    "Coins": 281
}

DEFAULT_ITEM_CLASSIFICATIONS = {
    # --- PROGRESSION ITEMS
    "Blueprint: Fake Audio Equipment": ItemClassification.progression,

    "Blueprint: Pretend Carrot": ItemClassification.progression,
    "Blueprint: Grappling Hook": ItemClassification.progression,

    "Blueprint: Complete Crossbow": ItemClassification.progression,

    "Blueprint: Makeshift Rocket Thruster": ItemClassification.progression,
    "Blueprint: Makeshift Ladder": ItemClassification.progression,

    "Blueprint: Fishing Rod": ItemClassification.progression,
    "Blueprint: Cake": ItemClassification.progression,

    "Blueprint: Breathable Trash Bag": ItemClassification.progression,

    "Blueprint: Bed Dummy": ItemClassification.progression,
    "Blueprint: Guard Outfit": ItemClassification.progression,

    "Blueprint: Security Pass": ItemClassification.progression,
    "Blueprint: Plastic Red Key": ItemClassification.progression,
    "Blueprint: Plastic Cyan Key": ItemClassification.progression,
    "Blueprint: Key Mould Red": ItemClassification.progression,
    "Blueprint: Key Mould Cyan": ItemClassification.progression,
    "Blueprint: Makeshift Harness": ItemClassification.progression,
    "Blueprint: Parachute": ItemClassification.progression,

    "Blueprint: Contraband Pouch": ItemClassification.progression,
    "Blueprint: Makeshift Breathing Apparatus": ItemClassification.progression,
    "Blueprint: Energy Module": ItemClassification.progression,
    "Blueprint: Plastic Green Key": ItemClassification.progression,
    "Blueprint: Key Mould Green": ItemClassification.progression,

    # --- PRISON UNLOCKS
    "Center Perks 2.0 Prison Unlock": ItemClassification.progression,
    "Rattlesnake Springs Prison Unlock": ItemClassification.progression,
    "K.A.P.O.W Camp Prison Unlock": ItemClassification.progression,
    "H.M.P. Offshore Prison Unlock": ItemClassification.progression,
    "Fort Tundra Prison Unlock": ItemClassification.progression,
    "Area 17 Prison Unlock": ItemClassification.progression,
    "U.S.S. Anomaly Prison Unlock": ItemClassification.progression,
    "Cougar Creek Railroad Prison Unlock": ItemClassification.progression,
    "H.M.S. Orca Prison Unlock": ItemClassification.progression,
    "Air Force Con Prison Unlock": ItemClassification.progression,

    # --- PROGRESSIVE STATS
    "Progressive Strength": ItemClassification.progression,
    "Progressive Stamina": ItemClassification.progression,
    "Progressive Intellect": ItemClassification.progression,

    "Center Perks 2.0 - Progressive Strength": ItemClassification.progression,
    "Center Perks 2.0 - Progressive Stamina": ItemClassification.progression,
    "Center Perks 2.0 - Progressive Intellect": ItemClassification.progression,

    "Rattlesnake Springs - Progressive Strength": ItemClassification.progression,
    "Rattlesnake Springs - Progressive Stamina": ItemClassification.progression,
    "Rattlesnake Springs - Progressive Intellect": ItemClassification.progression,

    "K.A.P.O.W Camp - Progressive Strength": ItemClassification.progression,
    "K.A.P.O.W Camp - Progressive Stamina": ItemClassification.progression,
    "K.A.P.O.W Camp - Progressive Intellect": ItemClassification.progression,

    "H.M.P. Offshore - Progressive Strength": ItemClassification.progression,
    "H.M.P. Offshore - Progressive Stamina": ItemClassification.progression,
    "H.M.P. Offshore - Progressive Intellect": ItemClassification.progression,

    "Fort Tundra - Progressive Strength": ItemClassification.progression,
    "Fort Tundra - Progressive Stamina": ItemClassification.progression,
    "Fort Tundra - Progressive Intellect": ItemClassification.progression,

    "Area 17 - Progressive Strength": ItemClassification.progression,
    "Area 17 - Progressive Stamina": ItemClassification.progression,
    "Area 17 - Progressive Intellect": ItemClassification.progression,

    "U.S.S. Anomaly - Progressive Strength": ItemClassification.progression,
    "U.S.S. Anomaly - Progressive Stamina": ItemClassification.progression,
    "U.S.S. Anomaly - Progressive Intellect": ItemClassification.progression,

    "H.M.S. Orca - Progressive Intellect": ItemClassification.progression,


    # --- TOOL BLUEPRINTS
    "Blueprint: Multitool": ItemClassification.progression,
    "Blueprint: Tool Handle": ItemClassification.progression,
    "Blueprint: Flimsy Pickaxe": ItemClassification.progression,
    "Blueprint: Lightweight Pickaxe": ItemClassification.progression,
    "Blueprint: Sturdy Pickaxe": ItemClassification.progression,
    "Blueprint: Flimsy Cutters": ItemClassification.progression,
    "Blueprint: Lightweight Cutters": ItemClassification.progression,
    "Blueprint: Sturdy Cutters": ItemClassification.progression,
    "Blueprint: Flimsy Shovel": ItemClassification.progression,
    "Blueprint: Lightweight Shovel": ItemClassification.progression,
    "Blueprint: Sturdy Shovel": ItemClassification.progression,
    "Blueprint: Super Whip": ItemClassification.progression,
    # --- USEFUL ITEMS



    "Blueprint: Durable Contraband Pouch": ItemClassification.useful,
    "Blueprint: Fake Wall Block": ItemClassification.useful,
    "Blueprint: Fake Vent Cover": ItemClassification.useful,
    "Blueprint: Sheet Rope": ItemClassification.useful,
    "Blueprint: Timber Brace": ItemClassification.useful,
    "Blueprint: Super Metal Baton": ItemClassification.useful,
    "Blueprint: Super Knuckle Duster": ItemClassification.useful,

    "Blueprint: Makeshift Stungun": ItemClassification.useful,
    #"Blueprint: Gun Maker Kit": ItemClassification.useful,
    #"Blueprint: Moulded Gun": ItemClassification.useful,
    #"Blueprint: Fake Gun": ItemClassification.useful,

    # --- TRAPS
    "Max Heat Trap": ItemClassification.trap,
    "Cell Search Trap": ItemClassification.trap,
    "Lockdown Trap": ItemClassification.trap,
    "Butterfingers Trap": ItemClassification.trap,
    # "Contraband Purge Trap": ItemClassification.trap,

    # --- FILLER/JUNK
    "Soap": ItemClassification.filler,
    "Comb": ItemClassification.filler,
    "Toothpaste": ItemClassification.filler,
    "Toothbrush": ItemClassification.filler,
    "Roll Of Toilet Paper": ItemClassification.filler,
    "Soil": ItemClassification.filler,
    "Sock": ItemClassification.filler,
    "Magazine": ItemClassification.filler,
    "Book": ItemClassification.filler,
    "Foil": ItemClassification.filler,
    "Pair Of Rubber Gloves": ItemClassification.filler,
    "Nail Polish": ItemClassification.filler,
    "Mug": ItemClassification.filler,
    "Plastic Spoon": ItemClassification.filler,
    "Plastic Fork": ItemClassification.filler,
    "Plastic Knife": ItemClassification.filler,
    "Tea Bag": ItemClassification.filler,
    "Lump Of Sugar": ItemClassification.filler,
    "Bottle Of Milk": ItemClassification.filler,
    "Cookie": ItemClassification.filler,
    "Fine Art Brush": ItemClassification.filler,
    "Tube Of Art Paints": ItemClassification.filler,
    "Bed Sheet": ItemClassification.filler,
    "Pillow": ItemClassification.filler,
    "Pillow Case": ItemClassification.filler,
    "Inmate Outfit": ItemClassification.filler,
    "Coins": ItemClassification.filler,

}
fillerItems = []
trapItems = []
usefulItems = []
perimeter_escape_items = ["Blueprint: Multitool", "Blueprint: Flimsy Pickaxe", "Blueprint: Lightweight Pickaxe", "Blueprint: Sturdy Pickaxe", "Blueprint: Flimsy Cutters", "Blueprint: Lightweight Cutters", "Blueprint: Sturdy Cutters", "Blueprint: Flimsy Shovel", "Blueprint: Lightweight Shovel", "Blueprint: Sturdy Shovel", "Blueprint: Tool Handle",]
for item in DEFAULT_ITEM_CLASSIFICATIONS:
    if DEFAULT_ITEM_CLASSIFICATIONS[item] == ItemClassification.filler:
        fillerItems.append(item)
    if DEFAULT_ITEM_CLASSIFICATIONS[item] == ItemClassification.trap:
        trapItems.append(item)
    if DEFAULT_ITEM_CLASSIFICATIONS[item] == ItemClassification.useful:
        usefulItems.append(item)

class TheEscapists2Item(Item):
    game = "The Escapists 2"

def get_random_filler_item_name(world: TheEscapists2World) -> str:

    if world.random.randint(0, 99) < world.options.trap_chance:
        trapItem = trapItems[world.random.randint(0, len(trapItems) -1)]
        return trapItem

    fillerItem = fillerItems[world.random.randint(0, len(fillerItems) -1)]
    return fillerItem


def create_item_with_correct_classification(world: TheEscapists2World, name: str) -> TheEscapists2Item:
    classificaion = DEFAULT_ITEM_CLASSIFICATIONS[name]
    return TheEscapists2Item(name, classificaion, ITEM_NAME_TO_ID[name], world.player)

def create_all_items(world: TheEscapists2World) -> None:

#TODO: CHECK THESE PER PRISON - SOME SHOULD BE MADE IN MULTIPLE PRISONS (KEYS SPECIFICALLY)
    itempool: list[Item] = []
    validPrisonUnlocks = []
    need_red_key = False
    need_cyan_key = False
    need_green_key = False
    need_guard_outfit = False

    generate_Stats = False
    generate_Intellect = False

    if world.options.center_perks:
        validPrisonUnlocks.append("Center Perks 2.0 Prison Unlock")
        itempool.append(world.create_item("Blueprint: Fake Audio Equipment"))
        need_guard_outfit = True
        need_red_key = True
        need_cyan_key = True

    if world.options.rattlesnake_springs:
        validPrisonUnlocks.append("Rattlesnake Springs Prison Unlock")
        itempool.append(world.create_item("Blueprint: Complete Crossbow"))
        need_red_key = True
        need_cyan_key = True

    if world.options.kapow_camp:
        validPrisonUnlocks.append("K.A.P.O.W Camp Prison Unlock")
        itempool.append(world.create_item("Blueprint: Makeshift Rocket Thruster"))
        itempool.append(world.create_item("Blueprint: Makeshift Ladder"))
        need_guard_outfit = True
        need_red_key = True
        need_cyan_key = True


    if world.options.hmp_offshore:
        validPrisonUnlocks.append("H.M.P. Offshore Prison Unlock")
        itempool.append(world.create_item("Blueprint: Fishing Rod"))
        itempool.append(world.create_item("Blueprint: Breathable Trash Bag"))
        need_guard_outfit = True
        need_red_key = True
        need_cyan_key = True

    if world.options.fort_tundra:
        validPrisonUnlocks.append("Fort Tundra Prison Unlock")
        itempool.append(world.create_item("Blueprint: Bed Dummy"))
        itempool.append(world.create_item("Blueprint: Super Whip"))
        need_guard_outfit = True
        need_red_key = True
        need_cyan_key = True
        need_green_key = True

    if world.options.area_17:
        validPrisonUnlocks.append("Area 17 Prison Unlock")
        itempool.append(world.create_item("Blueprint: Security Pass"))
        need_guard_outfit = True
        need_red_key = True
        need_cyan_key = True

    if world.options.uss_anomaly:
        validPrisonUnlocks.append("U.S.S. Anomaly Prison Unlock")
        #Contraband Pouch required but should be in pool regardless - Hence being sat just outside this loop
        need_guard_outfit = True
        need_red_key = True
        need_cyan_key = True

    itempool.append(world.create_item("Blueprint: Contraband Pouch"))

    if len(validPrisonUnlocks) != 0:
        generate_Stats = True
        for item in perimeter_escape_items:
            itempool.append(world.create_item(item))

    if world.options.cougar_creek_railroad:
        validPrisonUnlocks.append("Cougar Creek Railroad Prison Unlock")
        itempool.append(world.create_item("Blueprint: Pretend Carrot"))
        itempool.append(world.create_item("Blueprint: Grappling Hook"))

    if world.options.hms_orca:
        generate_Intellect = True
        validPrisonUnlocks.append("H.M.S. Orca Prison Unlock")
        itempool.append(world.create_item("Blueprint: Makeshift Breathing Apparatus"))

    if world.options.air_force_con:
        validPrisonUnlocks.append("Air Force Con Prison Unlock")
        itempool.append(world.create_item("Blueprint: Makeshift Harness"))
        itempool.append(world.create_item("Blueprint: Parachute"))
        itempool.append(world.create_item("Blueprint: Energy Module"))

    if len(validPrisonUnlocks) == 0:
        raise OptionError("No prisons have been enabled. You must enable at least one prison")

    random_prison_unlock_value = world.random.randint(0, len(validPrisonUnlocks) - 1)
    starting_prison_unlock = world.create_item(validPrisonUnlocks[random_prison_unlock_value])
    validPrisonUnlocks.remove(validPrisonUnlocks[random_prison_unlock_value])

    for prisonUnlock in validPrisonUnlocks:
        itempool.append(world.create_item(prisonUnlock))

    # Stats
    options = world.options
    if generate_Stats:
        generate_Intellect = True

        increment = world.options.strength_step
        if world.options.strength_step != 0:
            if options.per_prison_checks.value == options.per_prison_checks.option_global:
                for i in range(30, 100, increment):
                    itempool.append(world.create_item("Progressive Strength"))

            if options.per_prison_checks.value == options.per_prison_checks.option_per_prison:
                if options.center_perks:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("Center Perks 2.0 - Progressive Strength"))
                if options.rattlesnake_springs:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("Rattlesnake Springs - Progressive Strength"))
                if options.kapow_camp:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("K.A.P.O.W Camp - Progressive Strength"))
                if options.hmp_offshore:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("H.M.P. Offshore - Progressive Strength"))
                if options.fort_tundra:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("Fort Tundra - Progressive Strength"))
                if options.area_17:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("Area 17 - Progressive Strength"))
                if options.uss_anomaly:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("U.S.S. Anomaly - Progressive Strength"))


        increment = world.options.stamina_step
        if world.options.stamina_step != 0:
            if options.per_prison_checks.value == options.per_prison_checks.option_global:
                for i in range(30, 100, increment):
                    itempool.append(world.create_item("Progressive Stamina"))

            if options.per_prison_checks.value == options.per_prison_checks.option_per_prison:
                if options.center_perks:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("Center Perks 2.0 - Progressive Stamina"))
                if options.rattlesnake_springs:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("Rattlesnake Springs - Progressive Stamina"))
                if options.kapow_camp:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("K.A.P.O.W Camp - Progressive Stamina"))
                if options.hmp_offshore:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("H.M.P. Offshore - Progressive Stamina"))
                if options.fort_tundra:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("Fort Tundra - Progressive Stamina"))
                if options.area_17:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("Area 17 - Progressive Stamina"))
                if options.uss_anomaly:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("U.S.S. Anomaly - Progressive Stamina"))

    else:
        world.options.strength_step.value = 0
        world.options.stamina_step.value = 0

    if generate_Intellect:
        increment = world.options.intellect_step
        if world.options.intellect_step != 0:
            if options.per_prison_checks.value == options.per_prison_checks.option_global:
                for i in range(30, 100, increment):
                    itempool.append(world.create_item("Progressive Intellect"))

            if options.per_prison_checks.value == options.per_prison_checks.option_per_prison:
                if options.center_perks:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("Center Perks 2.0 - Progressive Intellect"))
                if options.rattlesnake_springs:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("Rattlesnake Springs - Progressive Intellect"))
                if options.kapow_camp:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("K.A.P.O.W Camp - Progressive Intellect"))
                if options.hmp_offshore:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("H.M.P. Offshore - Progressive Intellect"))
                if options.fort_tundra:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("Fort Tundra - Progressive Intellect"))
                if options.area_17:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("Area 17 - Progressive Intellect"))
                if options.uss_anomaly:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("U.S.S. Anomaly - Progressive Intellect"))
                if options.hms_orca:
                    for i in range(30, 100, increment):
                        itempool.append(world.create_item("H.M.S. Orca - Progressive Intellect"))

    else:
        world.options.intellect_step.value = 0

    if need_red_key:
        itempool.append(world.create_item("Blueprint: Plastic Red Key"))
        itempool.append(world.create_item("Blueprint: Key Mould Red"))

    if need_cyan_key:
        itempool.append(world.create_item("Blueprint: Plastic Cyan Key"))
        itempool.append(world.create_item("Blueprint: Key Mould Cyan"))

    if need_green_key:
        itempool.append(world.create_item("Blueprint: Plastic Green Key"))
        itempool.append(world.create_item("Blueprint: Key Mould Green"))

    if need_guard_outfit:
        itempool.append(world.create_item("Blueprint: Guard Outfit"))

    for item in usefulItems:
        itempool.append(world.create_item(item))

    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    world.multiworld.itempool += itempool

    world.push_precollected(starting_prison_unlock)