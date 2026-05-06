"""
qPCR Master Mix and Sample Preparation Protocol
==================================================
This protocol transfers Luna Universal qPCR Master Mix, primers, template DNA,
and water to a 96-well final plate for qPCR analysis.

Reaction Volume: 40 µL total per well
- Master Mix: 20 µL
- Forward Primer: 5 µL
- Reverse Primer: 5 µL
- Template/Water: 5-10 µL

Well Layout:
- Reaction wells (A1, A3): Full reaction with template DNA
- NTC wells (A2, A4): No-template control with Biowater

Author: PRISM
Version: 1.0
"""

requirements = {"robotType": "OT-2"}
from opentrons import protocol_api

metadata = {
    "protocolName": "qPCR Master Mix and Sample Prep",
    "author": "PRISM",
    "description": "qPCR master mix preparation with Luna Universal qPCR Master Mix, primers, and samples",
    "apiLevel": "2.12",
    "info": "Prepares 96-well qPCR plate with master mix and samples for thermocycling",
    "name": "qPCR Master Mix",
    "version": "1.0"
}

def run(protocol: protocol_api.ProtocolContext):
    deck = {}
    pipettes = {}

    ################
    # load labware #
    ################
    # Final plate (destination) at deck position 1
    deck["1"] = protocol.load_labware("nest_96_wellplate_100ul_pcr_full_skirt", "1")
    deck["1"].set_offset(x=0.9, y=-0.5, z=0.6)

    # Reaction plate (source) at deck position 3
    deck["3"] = protocol.load_labware("nest_96_wellplate_100ul_pcr_full_skirt", "3")
    deck["3"].set_offset(x=1.0, y=1.4, z=5.7)

    # Tip rack at deck position 7
    deck["7"] = protocol.load_labware("opentrons_96_tiprack_20ul", "7")
    deck["7"].set_offset(x=0.2, y=1.6, z=-0.8)

    ###################
    # load pipettes   #
    ###################
    pipettes["left"] = protocol.load_instrument(
        "p20_single_gen2",
        "left",
        tip_racks=[deck["7"]]
    )

    ####################
    # execute commands #
    ####################

    # ============================================================
    # MASTER MIX TRANSFERS (20 µL each)
    # Source: Reaction plate wells A1, A2
    # Destination: Final plate wells A1, A2, A3, A4
    # ============================================================

    # Transfer 1: Master Mix A1 -> Final A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 20, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Transfer 2: Master Mix A2 -> Final A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A2"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 20, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Transfer 3: Master Mix A1 -> Final A2
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 20, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Transfer 4: Master Mix A2 -> Final A4
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A2"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 20, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # ============================================================
    # FORWARD PRIMER TRANSFERS (5 µL each)
    # Source: Reaction plate well D1
    # Destination: Final plate wells A1, A2, A3, A4
    # ============================================================

    # Transfer 5: Forward Primer D1 -> Final A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Transfer 6: Forward Primer D1 -> Final A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Transfer 7: Forward Primer D1 -> Final A2
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 5, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Transfer 8: Forward Primer D1 -> Final A4
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 5, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # ============================================================
    # REVERSE PRIMER TRANSFERS (5 µL each)
    # Source: Reaction plate well E1
    # Destination: Final plate wells A1, A2, A3, A4
    # ============================================================

    # Transfer 9: Reverse Primer E1 -> Final A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Transfer 10: Reverse Primer E1 -> Final A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Transfer 11: Reverse Primer E1 -> Final A2
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 5, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Transfer 12: Reverse Primer E1 -> Final A4
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 5, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # ============================================================
    # TEMPLATE DNA TRANSFERS (5 µL each) - Reaction wells only
    # Source: Reaction plate well H1
    # Destination: Final plate wells A1, A3 (reaction wells)
    # ============================================================

    # Transfer 13: Template DNA H1 -> Final A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["H1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Transfer 14: Template DNA H1 -> Final A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["H1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # ============================================================
    # BIOWATER TRANSFERS (10 µL each) - NTC wells only
    # Source: Reaction plate wells C1, C2
    # Destination: Final plate wells A2, A4 (NTC wells)
    # ============================================================

    # Transfer 15: Biowater C1 -> Final A2 (NTC)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(10.0, deck["3"]["C1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(10.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 10, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Transfer 16: Biowater C2 -> Final A4 (NTC)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(10.0, deck["3"]["C2"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(10.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 10, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()
