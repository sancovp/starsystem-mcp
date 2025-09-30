#!/usr/bin/env python3
"""
STARSYSTEM MCP Server - Master help system for Isaac's compound intelligence architecture

Provides unified understanding and configuration for the entire STARSYSTEM ecosystem.
Uses HEAVEN registry system with full reference resolution support.
"""

import os
import sys
import json
import traceback
import logging
from pathlib import Path
from fastmcp import FastMCP

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

try:
    from heaven_base.registry.registry_service import RegistryService
except ImportError as e:
    logger.error(f"Failed to import RegistryService: {e}")
    logger.error(traceback.format_exc())
    RegistryService = None

# Initialize MCP
mcp = FastMCP("STARSYSTEM")

@mcp.tool()
def help_me_understand_the_entire_system() -> str:
    """
    Get comprehensive overview of the entire STARSYSTEM compound intelligence architecture.
    
    Retrieves the master system definition from starsystem_help registry with full 
    reference resolution support including registry_key_ref, registry_object_ref, 
    and registry_all_ref patterns.
    
    Returns:
        Complete system definition with all registry references resolved
    """
    try:
        if not RegistryService:
            return """# 🌟 STARSYSTEM - Registry Service Not Available

Error: Could not import HEAVEN registry system. This means the HEAVEN framework 
is not properly installed or accessible.

Please ensure:
1. HEAVEN framework is installed at /home/GOD/heaven-framework-repo
2. heaven_base package is properly installed
3. Registry system dependencies are available

STARSYSTEM Components (when registry is available):
- STARSYSTEM__SEED (identity/perception management)
- STARSYSTEM__STARLOG (project workflow memory)
- STARSYSTEM__GIINT_STARPORT (cognitive separation engine)
- STARSYSTEM__CARTON (knowledge storage with Neo4j)
- STARSYSTEM__WAYPOINT (learning journey navigation)
- STARSYSTEM__HEAVEN (agent orchestration framework)

Master Sequence: SEED → STARLOG → Starship Flight Configs → Subchains"""

        # Initialize registry service
        registry_service = RegistryService()
        logger.info("Accessing starsystem_help registry for system definition")
        
        # Get the master system definition with full reference resolution
        system_def = registry_service.get("starsystem_help", "starsystem_def")
        
        if system_def:
            logger.info("Successfully retrieved system definition from starsystem_help registry")
            return system_def
        else:
            logger.warning("System definition not found in starsystem_help registry")
            return """# 🌟 STARSYSTEM - System Definition Not Found

The starsystem_help registry is accessible but the system definition is missing.

Available registries: {}

To populate the system definition, use:
registry_tool(operation="add", registry_name="starsystem_help", key="starsystem_def", value_str="...")

Core STARSYSTEM Components:
- STARSYSTEM__SEED: Identity unification and perception management
- STARSYSTEM__STARLOG: Project workflow memory and orchestration
- STARSYSTEM__GIINT_STARPORT: Cognitive separation for multi-fire intelligence
- STARSYSTEM__CARTON: Knowledge storage with Neo4j graph relationships
- STARSYSTEM__WAYPOINT: Systematic learning journey navigation
- STARSYSTEM__HEAVEN: Multi-agent orchestration and tool coordination

Master Workflow: SEED → STARLOG → Starship Flight → Subchains[GIINT|Waypoint|Carton|HEAVEN|...]""".format(
                ', '.join(registry_service.list_registries())
            )
            
    except Exception as e:
        logger.error(f"Error accessing STARSYSTEM registry: {e}")
        logger.error(traceback.format_exc())
        return f"""# 🌟 STARSYSTEM - Registry Access Error

Error accessing starsystem_help registry: {str(e)}

This indicates an issue with the HEAVEN registry system. The registry system
provides powerful reference resolution including:

• registry_key_ref=<registry>:<key> → "@<registry>/<key>" (locator strings)
• registry_object_ref=<registry>:<key> → resolved value with recursive resolution  
• registry_all_ref=<registry> → entire registry contents with resolution

Debug Information:
- Registry service import: {'Success' if RegistryService else 'Failed'}
- Error details: {str(e)}

Full traceback:
{traceback.format_exc()}

Please verify HEAVEN framework installation and registry system availability."""

def main():
    """Entry point for starsystem-server console script"""
    mcp.run()

if __name__ == "__main__":
    main()