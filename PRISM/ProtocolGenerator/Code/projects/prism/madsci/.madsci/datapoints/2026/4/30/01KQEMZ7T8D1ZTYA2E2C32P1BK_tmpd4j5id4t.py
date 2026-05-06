requirements = {"robotType": "OT-2"}
from opentrons import protocol_api

metadata = {
    "protocolName": "Luna Universal qPCR Reaction Assembly",
    "author": "PRISM",
    "description": "Assembles 4 qPCR reactions (2 test + 2 control) using Luna Universal qPCR Master Mix, primers, template DNA, and nuclease-free water, scaled 2.5x to 50 uL total volume per reaction",
    "apiLevel": "2.12",
    "info": "A Luna Universal qPCR reaction assembly protocol written by PRISM",
    "name": "Luna Universal qPCR Reaction Assembly",
    "version": "1.0",
}


def run(protocol: protocol_api.ProtocolContext):
    deck = {}
    pipettes = {}

    ################
    # load labware #
    ################

    # Final Plate (dest_plate) at deck position 1
    deck["1"] = protocol.load_labware("nest_96_wellplate_100ul_pcr_full_skirt", "1")
    deck["1"].set_offset(x=0.9, y=-0.5, z=0.6)

    # Reagent Plate (react_plate) at deck position 2
    deck["2"] = protocol.load_labware("nest_96_wellplate_100ul_pcr_full_skirt", "2")
    deck["2"].set_offset(x=0.9, y=-0.5, z=0.6)

    # Tip racks
    deck["7"] = protocol.load_labware("opentrons_96_tiprack_20ul", "7")
    deck["7"].set_offset(x=0.2, y=1.6, z=-0.8)
    deck["8"] = protocol.load_labware("opentrons_96_tiprack_20ul", "8")
    deck["8"].set_offset(x=0.2, y=1.6, z=-0.8)
    deck["10"] = protocol.load_labware("opentrons_96_tiprack_20ul", "10")
    deck["10"].set_offset(x=0.2, y=1.6, z=-0.8)

    # Pipette
    pipettes["left"] = protocol.load_instrument(
        "p20_single_gen2",
        "left",
        tip_racks=[deck["7"], deck["8"], deck["10"]],
    )

    ####################
    # execute commands #
    ####################

    # ============================================================
    # Test Reaction 1: Well A1
    # 25 uL Master Mix (A1) + 2.5 uL Fwd Primer (A3) + 2.5 uL Rev Primer (A4)
    # + 15 uL Water (A5) + 5 uL Template DNA (A6) = 50 uL total
    # ============================================================

    # 25 uL Luna Master Mix from Reagent A1 -> Dest A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(25.0, deck["2"]["A1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(25.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 20, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 2.5 uL Forward Primer from Reagent A3 -> Dest A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(2.5, deck["2"]["A3"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(2.5, deck["1"]["A1"])
    pipettes["left"].mix(3, 2.5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 2.5 uL Reverse Primer from Reagent A4 -> Dest A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(2.5, deck["2"]["A4"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(2.5, deck["1"]["A1"])
    pipettes["left"].mix(3, 2.5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 15 uL Nuclease-free Water from Reagent A5 -> Dest A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(15.0, deck["2"]["A5"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(15.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 15, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 5 uL Template DNA from Reagent A6 -> Dest A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["2"]["A6"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # ============================================================
    # Test Reaction 2: Well A3
    # 25 uL Master Mix (A2) + 2.5 uL Fwd Primer (A3) + 2.5 uL Rev Primer (A4)
    # + 15 uL Water (A5) + 5 uL Template DNA (A6) = 50 uL total
    # ============================================================

    # 25 uL Luna Master Mix from Reagent A2 -> Dest A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(25.0, deck["2"]["A2"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(25.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 20, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 2.5 uL Forward Primer from Reagent A3 -> Dest A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(2.5, deck["2"]["A3"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(2.5, deck["1"]["A3"])
    pipettes["left"].mix(3, 2.5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 2.5 uL Reverse Primer from Reagent A4 -> Dest A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(2.5, deck["2"]["A4"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(2.5, deck["1"]["A3"])
    pipettes["left"].mix(3, 2.5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 15 uL Nuclease-free Water from Reagent A5 -> Dest A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(15.0, deck["2"]["A5"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(15.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 15, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 5 uL Template DNA from Reagent A6 -> Dest A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["2"]["A6"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # ============================================================
    # Control Reaction 1: Well A5 (NO Template DNA)
    # 25 uL Master Mix (A1) + 2.5 uL Fwd Primer (A3) + 2.5 uL Rev Primer (A4)
    # + 20 uL Water (A5) = 50 uL total
    # ============================================================

    # 25 uL Luna Master Mix from Reagent A1 -> Dest A5
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(25.0, deck["2"]["A1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(25.0, deck["1"]["A5"])
    pipettes["left"].mix(3, 20, deck["1"]["A5"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 2.5 uL Forward Primer from Reagent A3 -> Dest A5
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(2.5, deck["2"]["A3"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(2.5, deck["1"]["A5"])
    pipettes["left"].mix(3, 2.5, deck["1"]["A5"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 2.5 uL Reverse Primer from Reagent A4 -> Dest A5
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(2.5, deck["2"]["A4"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(2.5, deck["1"]["A5"])
    pipettes["left"].mix(3, 2.5, deck["1"]["A5"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 20 uL Nuclease-free Water from Reagent A5 -> Dest A5
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["2"]["A5"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A5"])
    pipettes["left"].mix(3, 20, deck["1"]["A5"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # ============================================================
    # Control Reaction 2: Well A7 (NO Template DNA)
    # 25 uL Master Mix (A2) + 2.5 uL Fwd Primer (A3) + 2.5 uL Rev Primer (A4)
    # + 20 uL Water (A5) = 50 uL total
    # ============================================================

    # 25 uL Luna Master Mix from Reagent A2 -> Dest A7
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(25.0, deck["2"]["A2"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(25.0, deck["1"]["A7"])
    pipettes["left"].mix(3, 20, deck["1"]["A7"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 2.5 uL Forward Primer from Reagent A3 -> Dest A7
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(2.5, deck["2"]["A3"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(2.5, deck["1"]["A7"])
    pipettes["left"].mix(3, 2.5, deck["1"]["A7"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 2.5 uL Reverse Primer from Reagent A4 -> Dest A7
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(2.5, deck["2"]["A4"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(2.5, deck["1"]["A7"])
    pipettes["left"].mix(3, 2.5, deck["1"]["A7"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 20 uL Nuclease-free Water from Reagent A5 -> Dest A7
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["2"]["A5"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A7"])
    pipettes["left"].mix(3, 20, deck["1"]["A7"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # ============================================================
    # Post-transfer mixing: 10X mix at 20 uL in all destination wells
    # ============================================================
    for well in ["A1", "A3", "A5", "A7"]:
        pipettes["left"].pick_up_tip()
        pipettes["left"].well_bottom_clearance.aspirate = 1
        pipettes["left"].well_bottom_clearance.dispense = 1
        pipettes["left"].mix(10, 20, deck["1"][well])
        pipettes["left"].blow_out()
        pipettes["left"].drop_tip()
