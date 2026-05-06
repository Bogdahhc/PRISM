"""
qPCR Master Mix and Sample Distribution Protocol

This protocol performs liquid handling for qPCR setup:
- Dispenses Luna Master Mix to 4 wells (A1-A4)
- Adds Forward Primer to all 4 wells
- Adds Reverse Primer to all 4 wells
- Adds Biowater (controls) or Template DNA (reactions) to appropriate wells
- Final mixing of all reaction wells

Deck Layout:
- Deck 1: dest_plate (final plate, A1-A4 used)
- Deck 3: react_plate (source plate with reagents)
- Deck 7: Tip rack (opentrons_96_tiprack_20ul)
"""

requirements = {"robotType": "OT-2"}
from opentrons import protocol_api

metadata = {
    "protocolName": "qPCR Master Mix Distribution",
    "author": "PRISM",
    "description": "Automated qPCR reaction setup with Luna Master Mix, primers, and template",
    "apiLevel": "2.12",
    "info": "qPCR master mix distribution for 4 wells (A1-A4): A1,A3=reactions, A2,A4=controls",
    "name": "qPCR Master Mix Distribution",
    "version": "1.0"
}

def run(protocol: protocol_api.ProtocolContext):
    # Initialize deck and pipette dictionaries
    deck = {}
    pipettes = {}

    ################
    # load labware #
    ################
    # Destination plate (final plate with reactions)
    deck["1"] = protocol.load_labware("nest_96_wellplate_100ul_pcr_full_skirt", "1")
    deck["1"].set_offset(x=0.9, y=-0.5, z=0.6)

    # Source plate (reaction plate with reagents)
    deck["3"] = protocol.load_labware("nest_96_wellplate_100ul_pcr_full_skirt", "3")
    deck["3"].set_offset(x=1.0, y=1.4, z=5.7)

    # Tip rack
    deck["7"] = protocol.load_labware("opentrons_96_tiprack_20ul", "7")
    deck["7"].set_offset(x=0.2, y=1.6, z=-0.8)

    # Load pipette
    pipettes["left"] = protocol.load_instrument(
        "p20_single_gen2",
        "left",
        tip_racks=[deck["7"]]
    )

    ####################
    # execute commands #
    ####################

    # Source wells on react_plate (deck 3)
    source_master_mix = deck["3"]["A1"]   # Luna Master Mix
    source_fwd_primer = deck["3"]["D1"]   # Forward Primer
    source_rev_primer = deck["3"]["E1"]   # Reverse Primer
    source_biowater = [deck["3"]["C1"], deck["3"]["C2"], deck["3"]["C3"], deck["3"]["C4"]]  # Biowater
    source_template = deck["3"]["H1"]     # Template DNA

    # Destination wells on dest_plate (deck 1)
    dest_wells = {
        "A1": deck["1"]["A1"],  # Reaction (receives template)
        "A2": deck["1"]["A2"],  # Control (receives biowater)
        "A3": deck["1"]["A3"],  # Reaction (receives template)
        "A4": deck["1"]["A4"],  # Control (receives biowater)
    }

    # ========================================
    # Step 1-4: Transfer Luna Master Mix (20 µL) to A1, A2, A3, A4
    # ========================================
    for well_name, dest_well in dest_wells.items():
        pipettes["left"].pick_up_tip()
        pipettes["left"].well_bottom_clearance.aspirate = 1
        pipettes["left"].aspirate(20.0, source_master_mix)
        pipettes["left"].well_bottom_clearance.dispense = 1
        pipettes["left"].dispense(20.0, dest_well)
        pipettes["left"].mix(3, 20, dest_well)
        pipettes["left"].blow_out()
        pipettes["left"].drop_tip()

    # ========================================
    # Step 5-8: Transfer Forward Primer (5 µL) to A1, A2, A3, A4
    # ========================================
    for well_name, dest_well in dest_wells.items():
        pipettes["left"].pick_up_tip()
        pipettes["left"].well_bottom_clearance.aspirate = 1
        pipettes["left"].aspirate(5.0, source_fwd_primer)
        pipettes["left"].well_bottom_clearance.dispense = 1
        pipettes["left"].dispense(5.0, dest_well)
        pipettes["left"].mix(3, 5, dest_well)
        pipettes["left"].blow_out()
        pipettes["left"].drop_tip()

    # ========================================
    # Step 9-12: Transfer Reverse Primer (5 µL) to A1, A2, A3, A4
    # ========================================
    for well_name, dest_well in dest_wells.items():
        pipettes["left"].pick_up_tip()
        pipettes["left"].well_bottom_clearance.aspirate = 1
        pipettes["left"].aspirate(5.0, source_rev_primer)
        pipettes["left"].well_bottom_clearance.dispense = 1
        pipettes["left"].dispense(5.0, dest_well)
        pipettes["left"].mix(3, 5, dest_well)
        pipettes["left"].blow_out()
        pipettes["left"].drop_tip()

    # ========================================
    # Step 13-16: Transfer Biowater (5 µL) to A2 and A4 (controls)
    # ========================================
    control_wells = {
        "A2": (deck["1"]["A2"], source_biowater[1]),  # C2 for A2
        "A4": (deck["1"]["A4"], source_biowater[3]),   # C4 for A4
    }

    for well_name, (dest_well, biowater_src) in control_wells.items():
        pipettes["left"].pick_up_tip()
        pipettes["left"].well_bottom_clearance.aspirate = 1
        pipettes["left"].aspirate(5.0, biowater_src)
        pipettes["left"].well_bottom_clearance.dispense = 1
        pipettes["left"].dispense(5.0, dest_well)
        pipettes["left"].mix(3, 5, dest_well)
        pipettes["left"].blow_out()
        pipettes["left"].drop_tip()

    # ========================================
    # Step 17-18: Transfer Template DNA (5 µL) to A1 and A3 (reactions)
    # ========================================
    reaction_wells = {
        "A1": deck["1"]["A1"],  # Reaction well 1
        "A3": deck["1"]["A3"],  # Reaction well 2
    }

    for well_name, dest_well in reaction_wells.items():
        pipettes["left"].pick_up_tip()
        pipettes["left"].well_bottom_clearance.aspirate = 1
        pipettes["left"].aspirate(5.0, source_template)
        pipettes["left"].well_bottom_clearance.dispense = 1
        pipettes["left"].dispense(5.0, dest_well)
        pipettes["left"].mix(3, 5, dest_well)
        pipettes["left"].blow_out()
        pipettes["left"].drop_tip()

    # ========================================
    # Step 19: Final mixing - 10X with pipette set to 20 µL in all destination wells
    # ========================================
    for well_name, dest_well in dest_wells.items():
        pipettes["left"].pick_up_tip()
        pipettes["left"].well_bottom_clearance.aspirate = 1
        pipettes["left"].well_bottom_clearance.dispense = 1
        pipettes["left"].mix(10, 20, dest_well)
        pipettes["left"].blow_out()
        pipettes["left"].drop_tip()
