from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from BaseClasses import CollectionState
from rule_builder.rules import Has, HasAny

if TYPE_CHECKING:
    from .world import TheEscapists2World

max_escapes_possible = 0

def set_all_rules(world: TheEscapists2World) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)

CP2_Unlock = "Center Perks 2.0 Prison Unlock"
RSS_Unlock = "Rattlesnake Springs Prison Unlock"
KAPOW_Unlock = "K.A.P.O.W Camp Prison Unlock"
HMPOFF_Unlock = "H.M.P. Offshore Prison Unlock"
FT_Unlock = "Fort Tundra Prison Unlock"
A17_Unlock = "Area 17 Prison Unlock"
USSA_Unlock = "U.S.S. Anomaly Prison Unlock"
CCR_Unlock = "Cougar Creek Railroad Prison Unlock"
HMSO_Unlock = "H.M.S. Orca Prison Unlock"
AFC_Unlock = "Air Force Con Prison Unlock"

CP2 = "Center Perks 2.0"
RSS = "Rattlesnake Springs"
KAPOW = "K.A.P.O.W Camp"
HMPOFF = "H.M.P. Offshore"
FT = "Fort Tundra"
A17 = "Area 17"
USSA = "U.S.S. Anomaly"
CCR = "Cougar Creek Railroad"
HMSO = "H.M.S. Orca"
AFC = "Air Force Con"

def HasStat(world: TheEscapists2World, stat_to_check, value_to_get, prison) -> Has:
    if world.options.per_prison_checks.value == world.options.per_prison_checks.option_global:
        items_needed = get_items_required_for_stat_value(world, stat_to_check, value_to_get)
        return Has(f"Progressive {stat_to_check}", items_needed)

    if world.options.per_prison_checks.value == world.options.per_prison_checks.option_per_prison:
        #TAKE OUT PRISONS WHICH DONT HAVE STATS
        # CCR AND AFC (AND HSMO FOR STRENGTH AND STAM)

        if prison == CCR:
            return Has(CCR_Unlock)
        if prison == AFC:
            return Has(AFC_Unlock)

        if prison == HMSO:
            if stat_to_check != "Intellect":
                return Has(HMSO_Unlock)

        items_needed = get_items_required_for_stat_value(world, stat_to_check, value_to_get)
        return Has(f"{prison} - Progressive {stat_to_check}", items_needed)


def can_do_cut(world: TheEscapists2World, prison) -> Has:
    CAN_DO_CUT = (Has("Blueprint: Flimsy Cutters") & HasStat(world, "Intellect", 40, prison))
    return CAN_DO_CUT

def can_do_chip(world: TheEscapists2World, prison) -> Has:
    CAN_DO_CHIP = (Has("Blueprint: Flimsy Pickaxe") & HasStat(world, "Intellect", 40, prison) & Has("Blueprint: Tool Handle"))
    return CAN_DO_CHIP

def can_do_dig(world: TheEscapists2World, prison) -> Has:
    CAN_DO_DIG = (Has("Blueprint: Flimsy Shovel") & HasStat(world, "Intellect", 40, prison) & Has("Blueprint: Tool Handle"))
    return CAN_DO_DIG

def has_guard_outfit(world: TheEscapists2World, prison) -> Has:
    has_guard = Has("Blueprint: Guard Outfit") & HasStat(world, "Intellect", 40, prison)
    return has_guard

def has_infirmary_outfit(world: TheEscapists2World, prison) -> Has:
    has_infirmary = HasStat(world, "Intellect", 50, prison)
    return has_infirmary

def has_red_key(world: TheEscapists2World, prison) -> Has:
    has_red = HasStat(world, "Intellect", 60, prison) & Has("Blueprint: Plastic Red Key") & Has("Blueprint: Key Mould Red")
    return has_red

def has_cyan_key(world: TheEscapists2World, prison) -> Has:
    has_cyan = HasStat(world, "Intellect", 60, prison) & Has("Blueprint: Plastic Cyan Key") & Has("Blueprint: Key Mould Cyan")
    return has_cyan

def has_green_key(world: TheEscapists2World, prison) -> Has:
    has_green = HasStat(world, "Intellect", 60, prison) & Has("Blueprint: Plastic Green Key") & Has("Blueprint: Key Mould Green")
    return has_green

def has_contraband_pouch(world: TheEscapists2World, prison) -> Has:
    has_contraband_pouch = HasStat(world, "Intellect", 70, prison) & Has("Blueprint: Contraband Pouch")
    return has_contraband_pouch

#TODO: CHECK IF REQUIRED BEFORE RELEASE
def get_current_stat_value(world: TheEscapists2World, state: CollectionState, stat_to_check) -> None:
    if stat_to_check == "Strength":
        option_step = world.options.strength_step
        progressive_item = "Progressive Strength"
    elif stat_to_check == "Stamina" :
        option_step = world.options.stamina_step
        progressive_item = "Progressive Stamina"
    elif stat_to_check == "Intellect":
        option_step = world.options.intellect_step
        progressive_item = "Progressive Intellect"
    else:
        raise KeyError("Stat Value check not valid, value provided did not match a stat type.")

    num_of_progressives_received = state.count_from_list(progressive_item, world.player)

    current_stat_value = 30 + (num_of_progressives_received * option_step)

    if current_stat_value > 100:
        current_stat_value = 100

    else:
        return current_stat_value

def get_items_required_for_stat_value(world: TheEscapists2World, stat_to_check, value_to_get) -> int:
    if stat_to_check == "Strength":
        option_step = world.options.strength_step
    elif stat_to_check == "Stamina":
        option_step = world.options.stamina_step
    elif stat_to_check == "Intellect":
        option_step = world.options.intellect_step
    else:
        raise KeyError("Stat Value check not valid, value provided did not match a stat type. Can't return the items required for this stat value.")

    if option_step == 0:
        return 0

    items_required = 0
    for i in range(30, 100, option_step):
        if i >= value_to_get:
            return items_required
        items_required += 1
    return items_required


def set_all_entrance_rules(world: TheEscapists2World) -> None:
    global max_escapes_possible
    max_escapes_possible = 0
    if world.options.center_perks:
        to_center_perks = world.get_entrance("Menu to Center Perks")
        world.set_rule(to_center_perks, Has(CP2_Unlock))
        max_escapes_possible += 2

        world.set_rule(world.get_location("CP2.0 PE"), (can_do_chip(world, CP2) | can_do_dig(world, CP2) | can_do_cut(world, CP2)))
        world.set_rule(world.get_location("Escape: Perimeter Breakout (Center Perks 2.0)"), (can_do_chip(world, CP2) | can_do_dig(world, CP2) | can_do_cut(world, CP2)))

        world.set_rule(world.get_location("Escape: Meet the Crew (Center Perks 2.0)"), Has("Blueprint: Fake Audio Equipment") & HasStat(world, "Intellect", 50, CP2))
        world.set_rule(world.get_location("CP2.0 MTC"), Has("Blueprint: Fake Audio Equipment") & HasStat(world, "Intellect", 50, CP2))

        world.set_rule(world.get_location("Center Perks 2.0 Desk 29"), has_infirmary_outfit(world, CP2))
        world.set_rule(world.get_location("Center Perks 2.0 Desk 30"), has_cyan_key(world, CP2))
        world.set_rule(world.get_location("Center Perks 2.0 Desk 31"), has_cyan_key(world, CP2))
        world.set_rule(world.get_location("Center Perks 2.0 Desk 32"), has_red_key(world, CP2))
        world.set_rule(world.get_location("Center Perks 2.0 Desk 33"), has_red_key(world, CP2))
        world.set_rule(world.get_location("Center Perks 2.0 Desk 34"), has_red_key(world, CP2))
        world.set_rule(world.get_location("Center Perks 2.0 Contraband Desk"), has_guard_outfit(world, CP2) & has_red_key(world, CP2))

    if world.options.rattlesnake_springs:
        to_rattlesnake_springs = world.get_entrance("Menu to Rattlesnake Springs")
        world.set_rule(to_rattlesnake_springs, Has(RSS_Unlock))
        max_escapes_possible += 2

        world.set_rule(world.get_location("Escape: Perimeter Breakout (Rattlesnake Springs)"), can_do_dig(world, RSS))
        world.set_rule(world.get_location("RSS PE"), can_do_dig(world, RSS))

        world.set_rule(world.get_location("Escape: Zip It Up (Rattlesnake Springs)"), Has("Blueprint: Complete Crossbow") & has_red_key(world, RSS) & HasStat(world, "Intellect", 70, RSS))
        world.set_rule(world.get_location("RSS ZIU"), Has("Blueprint: Complete Crossbow") & has_cyan_key(world, RSS) & HasStat(world, "Intellect", 70, RSS))

        world.set_rule(world.get_location("Rattlesnake Springs Desk 22"), has_infirmary_outfit(world, RSS))
        world.set_rule(world.get_location("Rattlesnake Springs Desk 23"), has_cyan_key(world, RSS))
        world.set_rule(world.get_location("Rattlesnake Springs Desk 24"), has_cyan_key(world, RSS))

        world.set_rule(world.get_location("Rattlesnake Springs Desk 25"), has_red_key(world, RSS))
        world.set_rule(world.get_location("Rattlesnake Springs Desk 26"), has_red_key(world, RSS))
        world.set_rule(world.get_location("Rattlesnake Springs Desk 27"), has_red_key(world, RSS))
        world.set_rule(world.get_location("Rattlesnake Springs Desk 28"), has_red_key(world, RSS))
        world.set_rule(world.get_location("Rattlesnake Springs Desk 29"), has_red_key(world, RSS))
        world.set_rule(world.get_location("Rattlesnake Springs Desk 30"), has_red_key(world, RSS))
        world.set_rule(world.get_location("Rattlesnake Springs Desk 31"), has_red_key(world, RSS))
        world.set_rule(world.get_location("Rattlesnake Springs Desk 32"), has_red_key(world, RSS))
        world.set_rule(world.get_location("Rattlesnake Springs Desk 33"), has_red_key(world, RSS))
        world.set_rule(world.get_location("Rattlesnake Springs Desk 34"), has_red_key(world, RSS))
        world.set_rule(world.get_location("Rattlesnake Springs Contraband Desk"), has_red_key(world, RSS))

    if world.options.kapow_camp:
        to_kapow_camp = world.get_entrance("Menu to Kapow Camp")
        world.set_rule(to_kapow_camp, Has(KAPOW_Unlock))
        max_escapes_possible += 2

        world.set_rule(world.get_location("Escape: Perimeter Breakout (K.A.P.O.W Camp)"), (has_red_key(world, KAPOW) & can_do_cut(world, KAPOW)))
        world.set_rule(world.get_location("KAPOW PE"), (has_red_key(world, KAPOW) & can_do_cut(world, KAPOW)))

        world.set_rule(world.get_location("Escape: Speed McQueen (K.A.P.O.W Camp)"), HasStat(world, "Intellect", 40, KAPOW) & Has("Blueprint: Makeshift Rocket Thruster") & Has("Blueprint: Makeshift Ladder"))
        world.set_rule(world.get_location("KAPOW SM"), HasStat(world, "Intellect", 40, KAPOW) & Has("Blueprint: Makeshift Rocket Thruster") & Has("Blueprint: Makeshift Ladder"))

        world.set_rule(world.get_location("K.A.P.O.W Camp Desk 19"), has_infirmary_outfit(world, KAPOW))
        world.set_rule(world.get_location("K.A.P.O.W Camp Desk 20"), Has("Blueprint: Makeshift Ladder"))
        world.set_rule(world.get_location("K.A.P.O.W Camp Desk 21"), has_cyan_key(world, KAPOW))
        world.set_rule(world.get_location("K.A.P.O.W Camp Desk 22"), has_cyan_key(world, KAPOW))

        world.set_rule(world.get_location("K.A.P.O.W Camp Desk 23"), has_red_key(world, KAPOW))
        world.set_rule(world.get_location("K.A.P.O.W Camp Desk 24"), has_red_key(world, KAPOW))
        world.set_rule(world.get_location("K.A.P.O.W Camp Contraband Desk"), has_red_key(world, KAPOW) & has_guard_outfit(world, KAPOW))


    if world.options.hmp_offshore:
        to_hmp_offshore = world.get_entrance("Menu to HMP Offshore")
        world.set_rule(to_hmp_offshore, Has(HMPOFF_Unlock))
        max_escapes_possible += 3

        world.set_rule(world.get_location("Escape: Perimeter Breakout (H.M.P. Offshore)"), has_red_key(world, HMPOFF))
        world.set_rule(world.get_location("HMPOff PE"), has_red_key(world, HMPOFF))

        world.set_rule(world.get_location("Escape: Swimming With Dolphins  (H.M.P. Offshore)"), HasStat(world, "Intellect", 70, HMPOFF) & Has("Blueprint: Fishing Rod") & has_red_key(world, HMPOFF))
        world.set_rule(world.get_location("HMPOff SWD"), HasStat(world, "Intellect", 70, HMPOFF) & Has("Blueprint: Fishing Rod") & has_red_key(world, HMPOFF))

        world.set_rule(world.get_location("Escape: Trash Talk  (H.M.P. Offshore)"), HasStat(world, "Intellect", 60, HMPOFF) & Has("Blueprint: Breathable Trash Bag") & has_red_key(world, HMPOFF))
        world.set_rule(world.get_location("HMPOff TT"), HasStat(world, "Intellect", 60, HMPOFF) & Has("Blueprint: Breathable Trash Bag") & has_red_key(world, HMPOFF))

        world.set_rule(world.get_location("H.M.P. Offshore Desk 18"), has_infirmary_outfit(world, HMPOFF))
        world.set_rule(world.get_location("H.M.P. Offshore Desk 19"), has_cyan_key(world, HMPOFF))
        world.set_rule(world.get_location("H.M.P. Offshore Desk 20"), has_cyan_key(world, HMPOFF))
        world.set_rule(world.get_location("H.M.P. Offshore Desk 21"), has_cyan_key(world, HMPOFF))
        world.set_rule(world.get_location("H.M.P. Offshore Desk 22"), has_cyan_key(world, HMPOFF) & has_red_key(world, HMPOFF))
        world.set_rule(world.get_location("H.M.P. Offshore Desk 23"), has_red_key(world, HMPOFF))
        world.set_rule(world.get_location("H.M.P. Offshore Desk 24"), has_red_key(world, HMPOFF))
        world.set_rule(world.get_location("H.M.P. Offshore Desk 25"), has_red_key(world, HMPOFF))
        world.set_rule(world.get_location("H.M.P. Offshore Desk 26"), has_red_key(world, HMPOFF))
        world.set_rule(world.get_location("H.M.P. Offshore Desk 27"), has_red_key(world, HMPOFF))
        world.set_rule(world.get_location("H.M.P. Offshore Contraband Desk"), has_red_key(world, HMPOFF) & has_guard_outfit(world, HMPOFF))

    if world.options.fort_tundra:
        to_fort_tundra = world.get_entrance("Menu to Fort Tundra")
        world.set_rule(to_fort_tundra, Has(FT_Unlock))
        max_escapes_possible += 2

        green_key_method = can_do_dig(world, FT) & has_green_key(world, FT) & Has("Blueprint: Contraband Pouch")
        red_key_method = has_red_key(world, FT) & can_do_dig(world, FT)

        world.set_rule(world.get_location("Escape: Perimeter Breakout (Fort Tundra)"), green_key_method | red_key_method)
        world.set_rule(world.get_location("FT PE"), green_key_method | red_key_method)

        world.set_rule(world.get_location("Escape: Rock-hammer Hard Place (Fort Tundra)"), can_do_cut(world, FT) & HasStat(world, "Intellect", 70, FT) & Has("Blueprint: Super Whip"))
        world.set_rule(world.get_location("FT RHHP"), can_do_cut(world, FT) & HasStat(world, "Intellect", 70, FT)& Has("Blueprint: Super Whip")) #The Rock Hammer is acquired via a quest

        world.set_rule(world.get_location("Fort Tundra Desk 27"), has_infirmary_outfit(world, FT))
        world.set_rule(world.get_location("Fort Tundra Desk 28"), has_cyan_key(world, FT))
        world.set_rule(world.get_location("Fort Tundra Desk 29"), has_red_key(world, FT) & has_contraband_pouch(world, FT))
        world.set_rule(world.get_location("Fort Tundra Desk 30"), has_red_key(world, FT) & has_contraband_pouch(world, FT))
        world.set_rule(world.get_location("Fort Tundra Desk 31"), has_red_key(world, FT) & has_contraband_pouch(world, FT))
        world.set_rule(world.get_location("Fort Tundra Desk 32"), has_red_key(world, FT) & has_contraband_pouch(world, FT))
        world.set_rule(world.get_location("Fort Tundra Desk 33"), has_red_key(world, FT) & has_contraband_pouch(world, FT))
        world.set_rule(world.get_location("Fort Tundra Contraband Desk"), has_red_key(world, FT) & has_guard_outfit(world, FT) & has_contraband_pouch(world, FT))

    if world.options.area_17:
        to_area_17 = world.get_entrance("Menu to Area 17")
        world.set_rule(to_area_17, Has(A17_Unlock))
        max_escapes_possible += 2

        world.set_rule(world.get_location("Escape: Perimeter Breakout (Area 17)"), has_red_key(world, A17) & can_do_cut(world, A17) & (can_do_chip(world, A17) | can_do_dig(world, A17)))
        world.set_rule(world.get_location("A17 PE"), has_red_key(world, A17) & can_do_cut(world, A17) & (can_do_chip(world, A17) | can_do_dig(world, A17)))

        world.set_rule(world.get_location("Escape: I'm Only Human (Area 17)"), HasStat(world, "Intellect", 60, A17) & Has("Blueprint: Security Pass") & has_red_key(world, A17) & has_cyan_key(world, A17))
        world.set_rule(world.get_location("A17 IOH"), HasStat(world, "Intellect", 60, A17) & Has("Blueprint: Security Pass") & has_red_key(world, A17) & has_cyan_key(world, A17))

        world.set_rule(world.get_location("Area 17 Desk 13"), has_infirmary_outfit(world, A17))
        world.set_rule(world.get_location("Area 17 Desk 14"), has_cyan_key(world, A17))
        world.set_rule(world.get_location("Area 17 Desk 15"), has_red_key(world, A17))
        world.set_rule(world.get_location("Area 17 Desk 16"), has_red_key(world, A17))
        world.set_rule(world.get_location("Area 17 Desk 17"), (has_red_key(world, A17) | has_infirmary_outfit(world, A17)))
        world.set_rule(world.get_location("Area 17 Desk 18"), has_red_key(world, A17) | has_cyan_key(world, A17))
        world.set_rule(world.get_location("Area 17 Desk 19"), (has_red_key(world, A17) | has_infirmary_outfit(world, A17)))
        world.set_rule(world.get_location("Area 17 Desk 20"), (has_red_key(world, A17) | has_infirmary_outfit(world, A17)))
        world.set_rule(world.get_location("Area 17 Desk 21"), has_red_key(world, A17))
        world.set_rule(world.get_location("Area 17 Desk 22"), has_red_key(world, A17))
        world.set_rule(world.get_location("Area 17 Desk 23"), has_red_key(world, A17))
        world.set_rule(world.get_location("Area 17 Desk 24"), (has_red_key(world, A17) | has_infirmary_outfit(world, A17)))
        world.set_rule(world.get_location("Area 17 Desk 25"), (has_red_key(world, A17) | has_infirmary_outfit(world, A17)))
        world.set_rule(world.get_location("Area 17 Desk 26"), has_red_key(world, A17))
        world.set_rule(world.get_location("Area 17 Desk 27"), has_red_key(world, A17))
        world.set_rule(world.get_location("Area 17 Contraband Desk"), has_red_key(world, A17) & has_guard_outfit(world, A17))

    if world.options.uss_anomaly:
        to_uss_anomaly = world.get_entrance("Menu to USS Anomaly")
        world.set_rule(to_uss_anomaly, Has(USSA_Unlock))
        max_escapes_possible += 2

        no_key_method = can_do_cut(world, USSA)
        red_key_method = has_red_key(world, USSA)

        world.set_rule(world.get_location("Escape: Perimeter Breakout (U.S.S. Anomaly)"), (no_key_method | red_key_method))
        world.set_rule(world.get_location("USSA PE"), (no_key_method | red_key_method))

        world.set_rule(world.get_location("Escape: Race From Space (U.S.S. Anomaly)"), HasStat(world, "Intellect", 60, USSA) & Has("Blueprint: Contraband Pouch") & has_red_key(world, USSA))
        world.set_rule(world.get_location("USSA RFS"), HasStat(world, "Intellect", 60, USSA) & Has("Blueprint: Contraband Pouch") & has_red_key(world, USSA))

        world.set_rule(world.get_location("U.S.S. Anomaly Desk 15"), has_red_key(world, USSA))
        world.set_rule(world.get_location("U.S.S. Anomaly Desk 19"), has_red_key(world, USSA))
        world.set_rule(world.get_location("U.S.S. Anomaly Desk 23"), has_red_key(world, USSA))
        world.set_rule(world.get_location("U.S.S. Anomaly Desk 24"), can_do_cut(world, USSA))
        world.set_rule(world.get_location("U.S.S. Anomaly Desk 25"), has_cyan_key(world, USSA))
        world.set_rule(world.get_location("U.S.S. Anomaly Desk 26"), has_cyan_key(world, USSA))
        world.set_rule(world.get_location("U.S.S. Anomaly Contraband Desk"), has_red_key(world, USSA) & has_guard_outfit(world, USSA))

    if world.options.cougar_creek_railroad:
        to_cougar_creek = world.get_entrance("Menu to Cougar Creek")
        world.set_rule(to_cougar_creek, Has(CCR_Unlock))
        max_escapes_possible += 2

        world.set_rule(world.get_location("Escape: My Little Phoney (Cougar Creek Railroad)"), Has("Blueprint: Pretend Carrot") & HasStat(world, "Intellect", 30, CCR))
        world.set_rule(world.get_location("CCR MLP"), Has("Blueprint: Pretend Carrot") & HasStat(world, "Intellect", 30, CCR))

        world.set_rule(world.get_location("Escape: Hooked On You (Cougar Creek Railroad)"), Has("Blueprint: Grappling Hook") & HasStat(world, "Intellect", 70, CCR))
        world.set_rule(world.get_location("CCR HOY"), Has("Blueprint: Grappling Hook") & HasStat(world, "Intellect", 70, CCR))

    if world.options.hms_orca:
        to_hms_orca = world.get_entrance("Menu to HMS Orca")
        world.set_rule(to_hms_orca, Has(HMSO_Unlock))
        max_escapes_possible += 2

        world.set_rule(world.get_location("Escape: Scuba Doo (H.M.S. Orca)"), Has("Blueprint: Makeshift Breathing Apparatus") & HasStat(world, "Intellect", 60, HMSO))
        world.set_rule(world.get_location("HMSO SD"), Has("Blueprint: Makeshift Breathing Apparatus") & HasStat(world, "Intellect", 60, HMSO))

        #Escape: Wave Goodbye only needs access to orca (Nothing needs to be crafted)
        #Which also means the event does not need a set rule

    if world.options.air_force_con:
        to_air_force_con = world.get_entrance("Menu to Air Force Con")
        world.set_rule(to_air_force_con, Has(AFC_Unlock))
        max_escapes_possible += 2

        world.set_rule(world.get_location("Escape: Plane Crazy (Air Force Con)"), Has("Blueprint: Makeshift Harness") & Has("Blueprint: Parachute") & HasStat(world, "Intellect", 30, AFC))
        world.set_rule(world.get_location("AFC PC"), Has("Blueprint: Makeshift Harness") & Has("Blueprint: Parachute") & HasStat(world, "Intellect", 30, AFC))

        world.set_rule(world.get_location("Escape: Passport To Freedom (Air Force Con)"), Has("Blueprint: Energy Module") & HasStat(world, "Intellect", 60, AFC))
        world.set_rule(world.get_location("AFC PTF"), Has("Blueprint: Energy Module") & HasStat(world, "Intellect", 60, AFC))


def set_all_location_rules(world: TheEscapists2World) -> None:
#    logging.warning("Job locations currently disabled for fuzz testing. Please notify the dev (BigCelery842906) if you get this notification")
    if world.options.rattlesnake_springs or world.options.hmp_offshore:
        world.set_rule(world.get_location("Job: Woodwork"), HasAny(RSS_Unlock, HMPOFF_Unlock) &
                       ((HasStat(world, "Strength", 30, RSS) & HasStat(world, "Intellect", 40, RSS)) |
                        (HasStat(world, "Strength", 30, HMPOFF) & HasStat(world, "Intellect", 40, HMPOFF))))

    if world.options.center_perks or world.options.rattlesnake_springs:
        world.set_rule(world.get_location("Job: Shoemaker"), HasAny(CP2_Unlock, RSS_Unlock) &
                       ((HasStat(world, "Strength", 40, CP2) & HasStat(world, "Intellect", 80, CP2)) |
                        (HasStat(world, "Strength", 40, RSS) & HasStat(world, "Intellect", 80, RSS))))

    if world.options.hmp_offshore or world.options.fort_tundra or world.options.area_17:
        world.set_rule(world.get_location("Job: Blacksmith"), HasAny(HMPOFF_Unlock, FT_Unlock, A17_Unlock) &
                       ((HasStat(world, "Strength", 50, HMPOFF) & HasStat(world, "Intellect", 80, HMPOFF)) |
                       (HasStat(world, "Strength", 50, FT) & HasStat(world, "Intellect", 80, FT)) |
                       (HasStat(world, "Strength", 50, A17) & HasStat(world, "Intellect", 80, A17))))

    if world.options.hmp_offshore or world.options.uss_anomaly:
        world.set_rule(world.get_location("Job: Mining"), HasAny(HMPOFF_Unlock, USSA_Unlock) &
                       ((HasStat(world, "Strength", 70, HMPOFF) & HasStat(world, "Intellect", 50, HMPOFF)) |
                        (HasStat(world, "Strength", 70, USSA) & HasStat(world, "Intellect", 50, USSA))))

    if world.options.kapow_camp or world.options.fort_tundra or world.options.area_17:
        world.set_rule(world.get_location("Job: Plumbing"), HasAny(KAPOW_Unlock, FT_Unlock, A17_Unlock) &
                       ((HasStat(world, "Strength", 40, KAPOW) & HasStat(world, "Intellect", 40, KAPOW)) |
                       (HasStat(world, "Strength", 40, FT) & HasStat(world, "Intellect", 40, FT)) |
                       (HasStat(world, "Strength", 40, A17) & HasStat(world, "Intellect", 40, A17))))

    if world.options.area_17 or world.options.uss_anomaly:
        world.set_rule(world.get_location("Job: Engineering"), HasAny(A17_Unlock, USSA_Unlock) &
                       ((HasStat(world, "Strength", 30, A17) & HasStat(world, "Intellect", 80, A17)) |
                       (HasStat(world, "Strength", 30, USSA) & HasStat(world, "Intellect", 80, USSA))))

    if world.options.kapow_camp or world.options.uss_anomaly:
        world.set_rule(world.get_location("Job: Kitchen"), HasAny(KAPOW_Unlock, USSA_Unlock) &
                       ((HasStat(world, "Strength", 30, KAPOW) & HasStat(world, "Intellect", 40, KAPOW)) |
                        (HasStat(world, "Strength", 30, USSA) & HasStat(world, "Intellect", 40, USSA))))
        world.set_rule(world.get_location("Job: Farming"), HasAny(KAPOW_Unlock, USSA_Unlock) &
                       ((HasStat(world, "Strength", 30, KAPOW) & HasStat(world, "Intellect", 30, KAPOW)) |
                        (HasStat(world, "Strength", 30, USSA) & HasStat(world, "Intellect", 30, USSA))))

    if world.options.center_perks or world.options.rattlesnake_springs or world.options.area_17:
        world.set_rule(world.get_location("Job: Waste Disposal"), HasAny(CP2_Unlock, RSS_Unlock, A17_Unlock) &
                       ((HasStat(world, "Strength", 60, CP2) & HasStat(world, "Intellect", 30, CP2)) |
                       (HasStat(world, "Strength", 60, RSS) & HasStat(world, "Intellect", 30, RSS)) |
                       (HasStat(world, "Strength", 60, A17) & HasStat(world, "Intellect", 30, A17))))

    if world.options.center_perks or world.options.kapow_camp:
        world.set_rule(world.get_location("Job: Mail Sorting"), HasAny(CP2_Unlock, KAPOW_Unlock) &
                       ((HasStat(world, "Strength", 30, CP2) & HasStat(world, "Intellect", 40, CP2)) |
                       (HasStat(world, "Strength", 30, KAPOW) & HasStat(world, "Intellect", 40, KAPOW))))

    if world.options.hmp_offshore or world.options.fort_tundra:
        world.set_rule(world.get_location("Job: Canine Carer"), HasAny(HMPOFF_Unlock, FT_Unlock) &
                       ((HasStat(world, "Strength", 30, HMPOFF) & HasStat(world, "Intellect", 30, HMPOFF)) |
                       (HasStat(world, "Strength", 30, FT) & HasStat(world, "Intellect", 30, FT))))

    if world.options.center_perks or world.options.rattlesnake_springs or world.options.fort_tundra:
        world.set_rule(world.get_location("Job: Painting"), HasAny(CP2_Unlock, RSS_Unlock, FT_Unlock) &
                       ((HasStat(world, "Strength", 40, CP2) & HasStat(world, "Intellect", 30, CP2)) |
                       (HasStat(world, "Strength", 40, RSS) & HasStat(world, "Intellect", 30, RSS)) |
                       (HasStat(world, "Strength", 40, FT) & HasStat(world, "Intellect", 30, FT))))

    options = world.options
    if options.per_prison_checks.value == options.per_prison_checks.option_global:
        if options.center_perks or options.rattlesnake_springs or options.kapow_camp or options.hmp_offshore or options.fort_tundra or options.area_17 or options.uss_anomaly:
            temp_locations = []

            increment = world.options.strength_step
            if increment != 0:
                temp_locations.append("Strength Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Strength Stat: {i}")

            increment = world.options.stamina_step
            if increment != 0:
                temp_locations.append("Stamina Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Stamina Stat: {i}")

            increment = world.options.intellect_step
            if increment != 0:
                temp_locations.append("Intellect Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Intellect Stat: {i}")

            for i in range(0, len(temp_locations)):
                world.set_rule(world.get_location(temp_locations[i]), HasAny(CP2_Unlock, RSS_Unlock, KAPOW_Unlock, HMPOFF_Unlock, FT_Unlock, A17_Unlock, USSA_Unlock))

        if options.hms_orca:
            temp_locations = []

            increment = world.options.intellect_step
            if increment != 0:
                temp_locations.append("Intellect Stat: Max")

                for i in range(30, 100, increment):
                    temp_locations.append(f"Intellect Stat: {i}")

            for i in range(0, len(temp_locations)):
                world.set_rule(world.get_location(temp_locations[i]), HasAny(CP2_Unlock, RSS_Unlock, KAPOW_Unlock, HMPOFF_Unlock, FT_Unlock, A17_Unlock, USSA_Unlock, HMSO_Unlock))


    if options.per_prison_checks.value == options.per_prison_checks.option_per_prison:

        increment = world.options.strength_step
        if increment != 0:
            if options.center_perks:
                temp_locations = []
                temp_locations.append("Center Perks 2.0 - Strength Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Center Perks 2.0 - Strength Stat: {i}")

                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(CP2_Unlock))

            if options.rattlesnake_springs:
                temp_locations = []
                temp_locations.append("Rattlesnake Springs - Strength Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Rattlesnake Springs - Strength Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(RSS_Unlock))

            if options.kapow_camp:
                temp_locations = []
                temp_locations.append("K.A.P.O.W Camp - Strength Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"K.A.P.O.W Camp - Strength Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(KAPOW_Unlock))

            if options.hmp_offshore:
                temp_locations = []
                temp_locations.append("H.M.P. Offshore - Strength Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"H.M.P. Offshore - Strength Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(HMPOFF_Unlock))

            if options.fort_tundra:
                temp_locations = []
                temp_locations.append("Fort Tundra - Strength Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Fort Tundra - Strength Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(FT_Unlock))

            if options.area_17:
                temp_locations = []
                temp_locations.append("Area 17 - Strength Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Area 17 - Strength Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(A17_Unlock))

            if options.uss_anomaly:
                temp_locations = []
                temp_locations.append("U.S.S. Anomaly - Strength Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"U.S.S. Anomaly - Strength Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(USSA_Unlock))

        increment = world.options.stamina_step
        if increment != 0:
            if options.center_perks:
                temp_locations = []
                temp_locations.append("Center Perks 2.0 - Stamina Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Center Perks 2.0 - Stamina Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(CP2_Unlock))

            if options.rattlesnake_springs:
                temp_locations = []
                temp_locations.append("Rattlesnake Springs - Stamina Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Rattlesnake Springs - Stamina Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(RSS_Unlock))

            if options.kapow_camp:
                temp_locations = []
                temp_locations.append("K.A.P.O.W Camp - Stamina Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"K.A.P.O.W Camp - Stamina Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(KAPOW_Unlock))

            if options.hmp_offshore:
                temp_locations = []
                temp_locations.append("H.M.P. Offshore - Stamina Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"H.M.P. Offshore - Stamina Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(HMPOFF_Unlock))

            if options.fort_tundra:
                temp_locations = []
                temp_locations.append("Fort Tundra - Stamina Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Fort Tundra - Stamina Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(FT_Unlock))

            if options.area_17:
                temp_locations = []
                temp_locations.append("Area 17 - Stamina Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Area 17 - Stamina Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(A17_Unlock))

            if options.uss_anomaly:
                temp_locations = []
                temp_locations.append("U.S.S. Anomaly - Stamina Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"U.S.S. Anomaly - Stamina Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(USSA_Unlock))

        increment = world.options.intellect_step
        if increment != 0:
            if options.center_perks:
                temp_locations = []
                temp_locations.append("Center Perks 2.0 - Intellect Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Center Perks 2.0 - Intellect Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(CP2_Unlock))

            if options.rattlesnake_springs:
                temp_locations = []
                temp_locations.append("Rattlesnake Springs - Intellect Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Rattlesnake Springs - Intellect Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(RSS_Unlock))

            if options.kapow_camp:
                temp_locations = []
                temp_locations.append("K.A.P.O.W Camp - Intellect Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"K.A.P.O.W Camp - Intellect Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(KAPOW_Unlock))

            if options.hmp_offshore:
                temp_locations = []
                temp_locations.append("H.M.P. Offshore - Intellect Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"H.M.P. Offshore - Intellect Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(HMPOFF_Unlock))

            if options.fort_tundra:
                temp_locations = []
                temp_locations.append("Fort Tundra - Intellect Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Fort Tundra - Intellect Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(FT_Unlock))

            if options.area_17:
                temp_locations = []
                temp_locations.append("Area 17 - Intellect Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"Area 17 - Intellect Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(A17_Unlock))

            if options.uss_anomaly:
                temp_locations = []
                temp_locations.append("U.S.S. Anomaly - Intellect Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"U.S.S. Anomaly - Intellect Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(USSA_Unlock))

            if  options.hms_orca:
                temp_locations = []
                temp_locations.append("H.M.S. Orca - Intellect Stat: Max")
                for i in range(30, 100, increment):
                    temp_locations.append(f"H.M.S. Orca - Intellect Stat: {i}")
                for i in range(0, len(temp_locations)):
                    world.set_rule(world.get_location(temp_locations[i]), HasAny(HMSO_Unlock))


def set_completion_condition(world: TheEscapists2World) -> None:
    yaml_unique_escapes_required = int(world.options.unique_escapes_required)
    if yaml_unique_escapes_required > max_escapes_possible:
        yaml_unique_escapes_required = max_escapes_possible
        logging.warning(f"The Escapists 2 - Slot {world.player_name} has too many required escapes, reducing to the max available given options provided (No action required)")
        world.options.unique_escapes_required.value = yaml_unique_escapes_required

    world.set_completion_rule(Has("Unique Escapes", count = yaml_unique_escapes_required))
