requirements = {"robotType": "OT-2"}
from opentrons import protocol_api

metadata = {
    "protocolName": "qPCR Reagent Transfer",
    "author": "PRISM",
    "description": "Transfer Luna Master Mix, primers, template DNA, and biowater to final qPCR plate",
    "apiLevel": "2.12",
    "info": "qPCR reagent preparation for 4 wells with all required components",
    "name": "qPCR Reagent Transfer",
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

    # Load single-channel pipette
    pipettes["left"] = protocol.load_instrument("p20_single_gen2", "left", tip_racks=[deck["7"]])

    ####################
    # execute commands #
    ####################

    # =====================================================================
    # Transfer 1: Luna Master Mix to final plate wells
    # Source: Reaction plate A1 -> Destination: Final plate A1
    # =====================================================================
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 20, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # =====================================================================
    # Transfer 2: Luna Master Mix to final plate wells
    # Source: Reaction plate A2 -> Destination: Final plate A2
    # =====================================================================
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A2"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 20, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # =====================================================================
    # Transfer 3: Luna Master Mix to final plate wells
    # Source: Reaction plate A1 -> Destination: Final plate A3
    # =====================================================================
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 20, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # =====================================================================
    # Transfer 4: Luna Master Mix to final plate wells
    # Source: Reaction plate A2 -> Destination: Final plate A4
    # =====================================================================
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A2"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 20, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # =====================================================================
    # Transfer 5-8: Forward Primer from D1 to all final plate wells
    # =====================================================================
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 5, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 5, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # =====================================================================
    # Transfer 9-12: Reverse Primer from E1 to all final plate wells
    # =====================================================================
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 5, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 5, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # =====================================================================
    # Transfer 13-14: Template DNA from H1 to A1 and A3 on final plate
    # =====================================================================
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["H1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["H1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # =====================================================================
    # Transfer 15-18: Biowater adjustments to final plate wells
    # =====================================================================
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["C1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(10.0, deck["3"]["C2"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(10.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 10, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["C3"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(10.0, deck["3"]["C4"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(10.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 10, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()
