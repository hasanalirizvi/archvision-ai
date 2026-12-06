def build_architectural_prompt(analysis_mode: str, room_area_sqft: float | None = None) -> str:
    """
    Constructs structured system and user prompts tailored for architectural
    visualization, interior material extraction, and spatial auditing.
    """
    area_context = (
        f"The approximate floor area provided by the designer is {room_area_sqft} sq. ft."
        if room_area_sqft
        else "Estimate proportional dimensions visually from standard furniture scale."
    )

    if analysis_mode == "boq":
        return (
            "You are a senior architectural visualizer and quantity surveyor. "
            f"{area_context} Analyze the attached interior/exterior 3D render or floor plan "
            "and return a structured JSON object with the following keys:\n"
            "1. 'space_type': Identified room or building type.\n"
            "2. 'materials': List of objects with 'element' (flooring, wall_cladding, ceiling, furniture), "
            "'material_spec', 'finish', and 'estimated_coverage'.\n"
            "3. 'lighting_setup': Breakdown of natural vs. artificial fixtures (kelvin warmth, cove lights, pendants).\n"
            "4. 'design_notes': Concise ergonomic or spatial improvement suggestions.\n"
            "Respond ONLY with valid JSON."
        )

    return (
        "You are an expert 3D visualization technical director (3ds Max / V-Ray / Corona workflow). "
        f"{area_context} Critique the attached architectural render and return a JSON object with:\n"
        "1. 'composition_score': Integer from 1 to 10.\n"
        "2. 'lighting_balance': Assessment of exposure, shadow softness, and highlight roll-off.\n"
        "3. 'shader_realism': Critique of PBR roughness, bump/displacement maps, and reflections.\n"
        "4. 'actionable_fixes': List of 3 concrete adjustments to elevate photorealism.\n"
        "Respond ONLY with valid JSON."
    )
