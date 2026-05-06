requirements = {"robotType": "OT-2"}
from opentrons import protocol_api

metadata = {
    "protocolName": "Luna qPCR Reaction Assembly",
    "author": "PRISM",
    "description": "Assembles qPCR reactions using Luna Universal qPCR Master Mix, primers, template DNA, and nuclease-free biowater",
    "apiLevel": "2.12",
    "info": "A Luna qPCR reaction assembly protocol written by PRISM",
    "name": "Luna qPCR Reaction Assembly",
    "version": "1.0",
}


def run(protocol: protocol_api.ProtocolContext):
    deck = {}
    pipettes = {}

    ################
    # load labware #
    ################

    # dest_plate - destination plate at deck position 1
    deck["1"] = protocol.load_labware("nest_96_wellplate_100ul_pcr_full_skirt", "1")
    deck["1"].set_offset(x=0.9, y=-0.5, z=0.6)

    # react_plate - reagent plate at deck position 3
    deck["3"] = protocol.load_labware("nest_96_wellplate_100ul_pcr_full_skirt", "3")
    deck["3"].set_offset(x=1.0, y=1.4, z=5.7)

    # Tip racks
    deck["7"] = protocol.load_labware("opentrons_96_tiprack_20ul", "7")
    deck["7"].set_offset(x=0.2, y=1.6, z=-0.8)
    deck["8"] = protocol.load_labware("opentrons_96_tiprack_20ul", "8")
    deck["8"].set_offset(x=0.2, y=1.6, z=-0.8)

    # Pipette
    pipettes["left"] = protocol.load_instrument(
        "p20_single_gen2",
        "left",
        tip_racks=[deck["7"], deck["8"]],
    )

    ####################
    # execute commands #
    ####################

    # Step 1: Transfer 20 uL Luna Universal qPCR Master Mix from react_plate to dest_plate
    # A1->A1 (reaction +Template)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 20, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # A2->A2 (control -Template)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A2"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 20, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # A1->A3 (reaction +Template)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 20, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # A2->A4 (control -Template)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(20.0, deck["3"]["A2"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(20.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 20, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Step 2: Transfer Nuclease-free Biowater from react_plate C1 to dest_plate
    # 5 uL -> A1 (reaction, total template vol = 5uL)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["C1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 10 uL -> A2 (control, extra biowater to compensate for missing template)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(10.0, deck["3"]["C1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(10.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 10, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 5 uL -> A3 (reaction, total template vol = 5uL)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["C1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # 10 uL -> A4 (control, extra biowater to compensate for missing template)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(10.0, deck["3"]["C1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(10.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 10, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Step 3: Transfer 5 uL Forward Primer from react_plate D1 to dest_plate
    # D1->A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # D1->A2
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 5, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # D1->A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # D1->A4
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["D1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 5, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Step 4: Transfer 5 uL Reverse Primer from react_plate E1 to dest_plate
    # E1->A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # E1->A2
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A2"])
    pipettes["left"].mix(3, 5, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # E1->A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # E1->A4
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["E1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A4"])
    pipettes["left"].mix(3, 5, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Step 5: Transfer 5 uL Template DNA from react_plate H1 to dest_plate
    # H1->A1 (reaction)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["H1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A1"])
    pipettes["left"].mix(3, 5, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # H1->A3 (reaction)
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].aspirate(5.0, deck["3"]["H1"])
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].dispense(5.0, deck["1"]["A3"])
    pipettes["left"].mix(3, 5, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # Step 6: Final mix 10x at 20 uL in all destination wells
    # A1
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].mix(10, 20, deck["1"]["A1"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # A2
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].mix(10, 20, deck["1"]["A2"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # A3
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].mix(10, 20, deck["1"]["A3"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()

    # A4
    pipettes["left"].pick_up_tip()
    pipettes["left"].well_bottom_clearance.aspirate = 1
    pipettes["left"].well_bottom_clearance.dispense = 1
    pipettes["left"].mix(10, 20, deck["1"]["A4"])
    pipettes["left"].blow_out()
    pipettes["left"].drop_tip()
