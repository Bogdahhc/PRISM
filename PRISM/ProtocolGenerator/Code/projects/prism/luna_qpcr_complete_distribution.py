"""
Luna qPCR Complete Distribution Protocol
==========================================
This protocol performs a complete Luna Universal qPCR setup including:
- Luna Master Mix distribution to wells A1-A4
- Forward and Reverse Primer distribution
- Biowater distribution for controls
- Template DNA distribution to reaction wells (A1, A3)

Reaction Volume: 40 µL per well
Reaction Wells: A1, A3 (receive Template DNA)
Control Wells: A2, A4 (receive Biowater only)

Author: PRISM
Version: 1.0
"""

requirements = {"robotType": "OT-2"}
from opentrons import protocol_api

metadata = {
    "protocolName": "Luna qPCR Complete Distribution",
    "author": "PRISM",
    "description": "Complete Luna Universal qPCR setup with master mix, primers, biowater, and template DNA",
    "apiLevel": "2.12",
    "info": "Automated qPCR reaction setup for 4 wells (A1-A4) with Luna Universal qPCR reagents",
    "name": "Luna qPCR Complete Distribution",
    "version": "1.0"
}

def run(protocol: protocol_api.ProtocolContext):
    # Initialize deck and pipettes dictionaries
    deck = {}
    pipettes = {}

    ################
    # load labware #
    ################
    # Reaction plate (deck 3) - contains all reagents
    deck["3"] = protocol.load_labware("nest_96_wellplate_100ul_pcr_full_skirt", "3")
    deck["3"].set_offset(x=1.0, y=1.4, z=5.7)

    # Final plate (deck 1) - destination for reactions
    deck["1"] = protocol.load_labware("nest_96_wellplate_100ul_pcr_full_skirt", "1")
    deck["1"].set_offset(x=0.9, y=-0.5, z=0.6)

    # Tip rack (deck 7)
    deck["7"] = protocol.load_labware("opentrons_96_tiprack_20ul", "7")
    deck["7"].set_offset(x=0.2, y=1.6, z=-0.8)

    # Load single-channel pipette
    pipettes["left"] = protocol.load_instrument(
        "p20_single_gen2",
        "left",
        tip_racks=[deck["7"]]
    )

    ####################
    # execute commands #
    ####################

    # ==========================================================================
    # STEP 1-4: Transfer Luna Master Mix (20 µL each) from Well A1 to Wells A1-A4
    # ==========================================================================
    # Master Mix to A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 20, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Master Mix to A2
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 20, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Master Mix to A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 20, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Master Mix to A4
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 20, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # ==========================================================================
    # STEP 5-8: Transfer Forward Primer (5 µL each) from Well D1 to Wells A1-A4
    # ==========================================================================
    # Forward Primer to A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Forward Primer to A2
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 5, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Forward Primer to A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Forward Primer to A4
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 5, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # ==========================================================================
    # STEP 9-12: Transfer Reverse Primer (5 µL each) from Well E1 to Wells A1-A4
    # ==========================================================================
    # Reverse Primer to A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Reverse Primer to A2
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 5, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Reverse Primer to A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Reverse Primer to A4
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 5, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # ==========================================================================
    # STEP 13-14: Transfer Template DNA (5 µL each) from Well H1 to Wells A1, A3
    # ==========================================================================
    # Template DNA to A1 (reaction well)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["H1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Template DNA to A3 (reaction well)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["H1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # ==========================================================================
    # STEP 15-18: Transfer Biowater (5 µL each) - correct order per workflow
    # ==========================================================================
    # Biowater from C1 to A1 (control well)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["C1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Biowater from C2 to A3 (control well)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["C2"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Biowater from C3 to A2 (control well)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["C3"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 5, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Biowater from C4 to A4 (control well)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["C4"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 5, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # ==========================================================================
    # POST-LIQUID HANDLING: Final mixing (10 cycles at 20 µL) in all destination wells
    # ==========================================================================
    # Mix in A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].mix(10, 20, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Mix in A2
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].mix(10, 20, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Mix in A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].mix(10, 20, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Mix in A4
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].mix(10, 20, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()
