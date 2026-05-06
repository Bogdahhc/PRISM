import os
import signal
from pathlib import Path
from typing import Annotated, Any

from madsci.node_module.helpers import action
from ot2_interface.config import OT2_Config
from ot2_rest_node import OT2Node, OT2NodeConfig

from slcore.robots.ot2.sim_ot2_interface import SimOT2_Driver


class SimOT2NodeConfig(OT2NodeConfig):
    """Configuration for the OT2 node module."""

    resource_server_url: str = "http://localhost:8013"
    "Temporary hack"

    ot2_ip: str = ""
    "Not used in simulation; setting a default value"

    zmq_server_url: str = "tcp://localhost:5555"
    "For Isaac Sim communication"

    env_id: int = 0
    "Environment ID for ZMQ routing"

    python_executable: str = "python"
    "Python executable to use for running protocols"


class SimOT2Node(OT2Node):
    """Node module for Opentrons Robots"""

    ot2_interface: SimOT2_Driver
    config: SimOT2NodeConfig = SimOT2NodeConfig()
    config_model = SimOT2NodeConfig

    def startup_handler(self) -> None:
        """Initialize the OT2 simulation node (replaces parent's real-device startup)."""
        self.logger.log("Node initializing...")
        temp_dir = Path.home() / ".madsci" / ".ot2_temp"
        temp_dir.mkdir(exist_ok=True)
        self.protocols_folder_path = str(
            temp_dir / self.node_definition.node_name / "protocols/"
        )
        self._create_ot2_templates()

        self.deck = self.resource_client.create_resource_from_template(
            template_name="ot2_deck",
            resource_name=f"ot2_{self.node_definition.node_name}_deck",
            add_to_database=True,
        )

        for i in range(1, 13):
            slot_name = f"ot2_{self.node_definition.node_name}_deck_slot_{i}"
            template_name = "ot2_trash_slot" if i == 12 else "ot2_deck_slot"
            slot = self.resource_client.create_resource_from_template(
                template_name=template_name,
                resource_name=slot_name,
                add_to_database=True,
            )
            try:
                self.resource_client.set_child(self.deck, str(i), slot)
            except Exception:
                self.logger.log(f"Deck slot {i} already exists")

        self.pipette_slots = {}
        for mount in ["left", "right"]:
            mount_slot = self.resource_client.create_resource_from_template(
                template_name="ot2_pipette_mount",
                resource_name=f"ot2_{self.node_definition.node_name}_{mount}_mount",
                add_to_database=True,
            )
            self.pipette_slots[mount] = mount_slot

        self.connect_robot()

        self.run_id = None
        self.startup_has_run = True
        self.logger.info("OT2 sim node initialized!")

    def connect_robot(self) -> None:
        """Initialize the OT2 interface"""
        self.ot2_interface = SimOT2_Driver(
            config=OT2_Config(ip=self.config.ot2_ip),
            zmq_server_url=self.config.zmq_server_url,
            env_id=self.config.env_id,
            python_executable=self.config.python_executable,
        )

        self.logger.log("OT2 node online")

    def shutdown_handler(self) -> None:
        """Clean up OT2 interface on shutdown."""
        if self.ot2_interface is not None:
            del self.ot2_interface
            self.ot2_interface = None
        self.shutdown_has_run = True

    @action(name="run_protocol", description="run a given opentrons protocol")
    def run_protocol(
        self,
        protocol: Annotated[Path, "Protocol File"],
        parameters: Annotated[dict[str, Any], "Parameters for insertion into the protocol"] = {},
    ):
        """Run a given protocol on the OT2"""
        return super().run_protocol(protocol, parameters)


if __name__ == "__main__":
    sim_ot2_node = SimOT2Node()
    sim_ot2_node.start_node()
