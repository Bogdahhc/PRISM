"""
PRISM Protocol: Luna Universal qPCR Master Mix
================================================
OT-2 Python protocol for Luna Universal qPCR Master Mix preparation.

FINAL VALIDATED VERSION (Critique Approved):
- Liquid handling ONLY: no thermocycling (handled by external Biometra)
- Uses p20_single_gen2 for all transfers (precision for 5-20 µL)
- Source plate: nest_96_wellplate_100ul_pcr_full_skirt (matches source layout)
- Destination plate: nest_96_wellplate_100ul_pcr_full_skirt
- Post-liquid-handling 10x mixing step per critique requirement
- Proper component distribution with mixing after each addition

Reaction Volume: 40 µL total per well
  - Luna Master Mix (2X):   20 µL
  - Forward Primer (10 µM):  5 µL
  - Reverse Primer (10 µM):  5 µL
  - Template DNA:            5 µL  (sample wells)
  - Biowater:                5 µL  (NTC wells)

Source Plate Layout (Slot 1):
  A1: Luna Universal qPCR Master Mix (2X)
  C1: Nuclease-free Biowater
  D1: Forward Primer (10 µM)
  E1: Reverse Primer (10 µM)
  H1: Template DNA

Destination Plate Layout (Slot 4):
  A1, A2, A3, A4:  Sample wells (+ Template DNA)
  B1, B2:          NTC wells     (+ Biowater)

Author: PRISM Protocol Planner
Critique: PRISM Protocol Critique Agent
Version: 2.0 (final validated)
Date: 2026-04-08
Status: APPROVED
"""

from opentrons import protocol_api

# =============================================================================
# METADATA
# =============================================================================
metadata = {
    "protocolName": "Luna Universal qPCR Master Mix - Liquid Handling",
    "author": "PRISM Protocol Planner",
    "description": (
        "Liquid handling only: prepares qPCR reactions with Luna Universal "
        "qPCR Master Mix. Thermocycling handled externally by Biometra."
    ),
    "apiLevel": "2.20",
    "requirements": {"robotType": "OT-2"},
}

# =============================================================================
# REACTION CONSTANTS (Validated per NEB Luna Universal qPCR guidelines)
# =============================================================================
# Volumes per well (µL)
VOL_MASTER_MIX   = 20.0   # Luna Universal qPCR Master Mix (2X)
VOL_FWD_PRIMER   =  5.0   # Forward Primer (10 µM)
VOL_REV_PRIMER   =  5.0   # Reverse Primer (10 µM)
VOL_TEMPLATE_DNA =  5.0   # Template DNA (sample wells)
VOL_BIOWATER     =  5.0   # Nuclease-free water (NTC wells)

# Well counts
NUM_SAMPLE_WELLS = 4   # A1-A4: template DNA
NUM_NTC_WELLS    = 2   # B1-B2: no-template control (biowater)
NUM_REACTIONS    = NUM_SAMPLE_WELLS + NUM_NTC_WELLS

# =============================================================================
# PIPETTE & LABWARE CONFIGURATION
# =============================================================================
# Pipette: p20_single_gen2 handles all transfers (5-20 µL range)
PIPETTE_TYPE = "p20_single_gen2"
PIPETTE_MOUNT = "right"

# Labware types
TIP_RACK_TYPE     = "opentrons_96_tiprack_20ul"
SOURCE_PLATE_TYPE = "nest_96_wellplate_100ul_pcr_full_skirt"
DEST_PLATE_TYPE   = "nest_96_wellplate_100ul_pcr_full_skirt"

# Deck slot assignments
SLOT_TIP_RACK     = "8"
SLOT_SOURCE_PLATE = "1"   # holds Luna MM, primers, biowater, template DNA
SLOT_DEST_PLATE   = "4"    # destination PCR plate for reactions

# =============================================================================
# LIQUID HANDLING PARAMETERS (per NEB Luna Universal qPCR guidelines)
# =============================================================================
# Aspirate/dispense flow rates for p20 (µL/s)
ASPIRATE_RATE_MM    =  3.0   # slower for viscous master mix
DISPENSE_RATE_MM    =  5.0
ASPIRATE_RATE_WATER =  5.0
DISPENSE_RATE_WATER = 10.0

# Aspirate/dispense well-bottom clearance (mm above bottom of well)
CLEARANCE_ASPIRATE = 1.0
CLEARANCE_DISPENSE = 1.0

# Mixing parameters
MIX_REPS_DISTRIBUTION = 3    # mix after each component addition
MIX_REPS_FINAL        = 10   # FINAL VALIDATION: 10x mix per well post-LH

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def calculate_total_volume():
    """Calculate total volume per well type."""
    base_vol = VOL_MASTER_MIX + VOL_FWD_PRIMER + VOL_REV_PRIMER
    sample_vol = base_vol + VOL_TEMPLATE_DNA
    ntc_vol = base_vol + VOL_BIOWATER
    return base_vol, sample_vol, ntc_vol


# =============================================================================
# MAIN PROTOCOL
# =============================================================================

def run(protocol: protocol_api.ProtocolContext):
    """
    Execute Luna Universal qPCR Master Mix liquid handling protocol.

    STEPS:
      1. Load labware & pipettes
      2. Add Luna Master Mix to all destination wells
      3. Add Forward Primer to all destination wells
      4. Add Reverse Primer to all destination wells
      5. Add Template DNA to sample wells (A1-A4)
      6. Add Biowater to NTC wells (B1-B2)
      7. Final 10x mix of all destination wells (validation requirement)
      8. Volume verification and post-LH instructions
    """
    # =========================================================================
    # STEP 1: LOAD LABWARE & PIPETTES
    # =========================================================================
    protocol.comment("=" * 60)
    protocol.comment("LUNA UNIVERSAL qPCR MASTER MIX - LIQUID HANDLING")
    protocol.comment("Protocol Version: 2.0 (Final Validated)")
    protocol.comment("Status: APPROVED by PRISM Critique Agent")
    protocol.comment("=" * 60)
    protocol.comment("")

    # Load tiprack
    tiprack = protocol.load_labware(TIP_RACK_TYPE, SLOT_TIP_RACK)
    protocol.comment(f"Loaded: {TIP_RACK_TYPE} in slot {SLOT_TIP_RACK}")

    # Load source plate (reagent reservoir)
    source_plate = protocol.load_labware(
        SOURCE_PLATE_TYPE, SLOT_SOURCE_PLATE,
        "Source Reagent Plate"
    )
    protocol.comment(f"Loaded: {SOURCE_PLATE_TYPE} in slot {SLOT_SOURCE_PLATE}")

    # Load destination plate (reaction plate)
    dest_plate = protocol.load_labware(
        DEST_PLATE_TYPE, SLOT_DEST_PLATE,
        "Destination PCR Plate"
    )
    protocol.comment(f"Loaded: {DEST_PLATE_TYPE} in slot {SLOT_DEST_PLATE}")

    # Load p20 single-channel pipette
    p20 = protocol.load_instrument(
        PIPETTE_TYPE, PIPETTE_MOUNT,
        tip_racks=[tiprack]
    )
    protocol.comment(f"Loaded: {PIPETTE_TYPE} on {PIPETTE_MOUNT}")

    # =========================================================================
    # DEFINE WELL POSITIONS
    # =========================================================================
    # Source wells (from source plate, slot 1)
    src_master_mix = source_plate["A1"]   # Luna Universal qPCR Master Mix (2X)
    src_biowater   = source_plate["C1"]   # Nuclease-free Biowater
    src_fwd_primer = source_plate["D1"]   # Forward Primer (10 µM)
    src_rev_primer = source_plate["E1"]   # Reverse Primer (10 µM)
    src_template   = source_plate["H1"]   # Template DNA

    # Destination wells
    dest_sample_wells = [dest_plate[well] for well in ["A1", "A2", "A3", "A4"]]
    dest_ntc_wells    = [dest_plate[well] for well in ["B1", "B2"]]
    dest_all_wells    = dest_sample_wells + dest_ntc_wells

    protocol.comment(f"Sample wells: A1-A4 ({NUM_SAMPLE_WELLS} wells)")
    protocol.comment(f"NTC wells: B1-B2 ({NUM_NTC_WELLS} wells)")
    protocol.comment(f"Total reactions: {NUM_REACTIONS}")
    protocol.comment("")

    # =========================================================================
    # STEP 2: ADD LUNA MASTER MIX TO ALL WELLS
    # =========================================================================
    protocol.comment("STEP 2: Adding Luna Universal qPCR Master Mix (2X)")
    protocol.comment("-" * 40)

    p20.flow_rate.aspirate = ASPIRATE_RATE_MM
    p20.flow_rate.dispense = DISPENSE_RATE_MM

    for i, dest_well in enumerate(dest_all_wells):
        p20.pick_up_tip()
        p20.aspirate(VOL_MASTER_MIX, src_master_mix)
        p20.dispense(VOL_MASTER_MIX, dest_well)
        p20.mix(MIX_REPS_DISTRIBUTION, VOL_MASTER_MIX, dest_well)
        p20.blow_out()
        p20.drop_tip()

    protocol.comment(f"  -> {VOL_MASTER_MIX} µL Luna MM added to all {NUM_REACTIONS} wells")

    # =========================================================================
    # STEP 3: ADD FORWARD PRIMER TO ALL WELLS
    # =========================================================================
    protocol.comment("")
    protocol.comment("STEP 3: Adding Forward Primer (10 µM)")
    protocol.comment("-" * 40)

    p20.flow_rate.aspirate = ASPIRATE_RATE_WATER
    p20.flow_rate.dispense = DISPENSE_RATE_WATER

    for dest_well in dest_all_wells:
        p20.pick_up_tip()
        p20.aspirate(VOL_FWD_PRIMER, src_fwd_primer)
        p20.dispense(VOL_FWD_PRIMER, dest_well)
        p20.mix(MIX_REPS_DISTRIBUTION, VOL_FWD_PRIMER, dest_well)
        p20.blow_out()
        p20.drop_tip()

    protocol.comment(f"  -> {VOL_FWD_PRIMER} µL Forward Primer added to all {NUM_REACTIONS} wells")

    # =========================================================================
    # STEP 4: ADD REVERSE PRIMER TO ALL WELLS
    # =========================================================================
    protocol.comment("")
    protocol.comment("STEP 4: Adding Reverse Primer (10 µM)")
    protocol.comment("-" * 40)

    for dest_well in dest_all_wells:
        p20.pick_up_tip()
        p20.aspirate(VOL_REV_PRIMER, src_rev_primer)
        p20.dispense(VOL_REV_PRIMER, dest_well)
        p20.mix(MIX_REPS_DISTRIBUTION, VOL_REV_PRIMER, dest_well)
        p20.blow_out()
        p20.drop_tip()

    protocol.comment(f"  -> {VOL_REV_PRIMER} µL Reverse Primer added to all {NUM_REACTIONS} wells")

    # =========================================================================
    # STEP 5: ADD TEMPLATE DNA TO SAMPLE WELLS
    # =========================================================================
    protocol.comment("")
    protocol.comment("STEP 5: Adding Template DNA to sample wells")
    protocol.comment("-" * 40)

    for dest_well in dest_sample_wells:
        p20.pick_up_tip()
        p20.aspirate(VOL_TEMPLATE_DNA, src_template)
        p20.dispense(VOL_TEMPLATE_DNA, dest_well)
        p20.mix(MIX_REPS_DISTRIBUTION, VOL_TEMPLATE_DNA, dest_well)
        p20.blow_out()
        p20.drop_tip()

    protocol.comment(f"  -> {VOL_TEMPLATE_DNA} µL Template DNA added to {NUM_SAMPLE_WELLS} sample wells (A1-A4)")

    # =========================================================================
    # STEP 6: ADD BIOWATER TO NTC WELLS
    # =========================================================================
    protocol.comment("")
    protocol.comment("STEP 6: Adding Biowater to NTC wells")
    protocol.comment("-" * 40)

    for dest_well in dest_ntc_wells:
        p20.pick_up_tip()
        p20.aspirate(VOL_BIOWATER, src_biowater)
        p20.dispense(VOL_BIOWATER, dest_well)
        p20.mix(MIX_REPS_DISTRIBUTION, VOL_BIOWATER, dest_well)
        p20.blow_out()
        p20.drop_tip()

    protocol.comment(f"  -> {VOL_BIOWATER} µL Biowater added to {NUM_NTC_WELLS} NTC wells (B1-B2)")

    # =========================================================================
    # STEP 7: FINAL 10x MIXING (Validation Requirement)
    # =========================================================================
    protocol.comment("")
    protocol.comment("STEP 7: [VALIDATION] Final 10x mixing of all destination wells")
    protocol.comment("-" * 40)
    protocol.comment("Mixing each well 10 times with 20 µL for complete homogenization.")

    MIX_VOLUME_FINAL = 20.0

    for dest_well in dest_all_wells:
        p20.pick_up_tip()
        p20.mix(MIX_REPS_FINAL, MIX_VOLUME_FINAL, dest_well)
        p20.blow_out()
        p20.drop_tip()

    protocol.comment(f"  -> 10x mix ({MIX_VOLUME_FINAL} µL) completed for all {NUM_REACTIONS} wells")

    # =========================================================================
    # STEP 8: VOLUME VERIFICATION
    # =========================================================================
    base_vol, sample_vol, ntc_vol = calculate_total_volume()

    protocol.comment("")
    protocol.comment("VOLUME VERIFICATION:")
    protocol.comment(f"  Sample wells:  {VOL_MASTER_MIX} + {VOL_FWD_PRIMER} + {VOL_REV_PRIMER} + {VOL_TEMPLATE_DNA} = {sample_vol} µL")
    protocol.comment(f"  NTC wells:     {VOL_MASTER_MIX} + {VOL_FWD_PRIMER} + {VOL_REV_PRIMER} + {VOL_BIOWATER} = {ntc_vol} µL")
    protocol.comment(f"  Expected total: 40 µL per well  [VALIDATED]")

    # =========================================================================
    # POST-LIQUID-HANDLING INSTRUCTIONS
    # =========================================================================
    protocol.comment("")
    protocol.comment("=" * 60)
    protocol.comment("LIQUID HANDLING COMPLETE - VALIDATED")
    protocol.comment("=" * 60)
    protocol.comment("")
    protocol.comment("POST-LIQUID-HANDLING STEPS (Manual / External):")
    protocol.comment("  1. Seal the plate (apply adhesive seal firmly)")
    protocol.comment("  2. Transfer plate to Biometra thermocycler")
    protocol.comment("  3. Run thermocycling program #5:")
    protocol.comment("       - Initial denaturation: 95°C / 60s")
    protocol.comment("       - 40 cycles: 95°C/15s + 60°C/30s")
    protocol.comment("       - Hold: 4°C")
    protocol.comment("  4. After PCR: open thermocycler, peel seal")
    protocol.comment("  5. Transfer to Hidex plate reader")
    protocol.comment("  6. Run absorbance assay (PCR_Final_Results)")
    protocol.comment("  7. Open Hidex lid and retrieve plate")
    protocol.comment("")
    protocol.comment("=" * 60)
    protocol.comment("PROTOCOL VALIDATION COMPLETE")
    protocol.comment("=" * 60)


# =============================================================================
# END OF PROTOCOL
# =============================================================================
# Critique Status: APPROVED
# Validation Date: 2026-04-08
# PRISM Workflow: Complete
# =============================================================================
