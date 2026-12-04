def classify_chess():

    results = [
        {
            "property": "Observability",
            "classification": "Fully Observable",
            "condition": "All chess pieces and their positions are visible.",
            "reason": "Both players can observe the complete chessboard."
        },
        {
            "property": "Determinism",
            "classification": "Deterministic",
            "condition": "Chess follows predefined rules.",
            "reason": "Every legal move has a predictable outcome."
        },
        {
            "property": "Episodic / Sequential",
            "classification": "Sequential",
            "condition": "Each move affects future moves.",
            "reason": "Current decisions influence subsequent game states."
        },
        {
            "property": "Static / Dynamic",
            "classification": "Static",
            "condition": "The board does not change while the player thinks.",
            "reason": "The chessboard remains unchanged when no clock is used."
        },
        {
            "property": "Discrete / Continuous",
            "classification": "Discrete",
            "condition": "Chess has 64 fixed squares.",
            "reason": "The board positions and available moves are distinct."
        }
    ]

    return results