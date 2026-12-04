offerings = {
    "CGprep": {
        "name": "Preparatory Classical Guitar",
        "instrument": "Guitar",
        "repertoire": [
            {"label": "Selection 1", "points": 25, "memory_points": 3},
            {"label": "Selection 2", "points": 25, "memory_points": 3},
            {"label": "Etude", "points": 12, "memory_points": 0},
        ],
        "sections": {
            "Diatonic Scales": {"Weight": 0.75, "items": ["C Major (One-Octave)", "A Harmonic Minor (One-Octave)", "A Melodic Minor (One-Octave)", "G Major (One-Octave)", "E Harmonic Minor (One-Octave)", "E Melodic Minor (One-Octave)"]},
            "Tremolando Scales": {"Weight": 0.75, "items": ["C Major Scale (One-Octave)", "A Harmonic Minor (One-Octave)", "A Melodic Minor (One-Octave)", "G Major (One-Octave)", "E Harmonic Minor (One-Octave)", "E Melodic Minor (One-Octave)"]},
            "Arpeggio Patterns": {"Weight": 0.75, "items": ["P-M-I", "P-I-M", "P-I-A", "P-A-I"]},
        },
    },
    "CG1": {
        "name": "Level 1 Classical Guitar",
        "instrument": "Guitar",
        "repertoire": [
            {"label": "Selection 1", "points": 25, "memory_points": 3},
            {"label": "Selection 2", "points": 25, "memory_points": 3},
            {"label": "Etude", "points": 12, "memory_points": 0},
        ],
        "sections": {
            "Diatonic Scales": {"Weight": 0.50, "items": ["G Major (Two-Octaves)", "E Harmonic Minor (Two-Octaves)", "E Melodic Minor (Two-Octaves)", "D Major (One-Octave)", "B Harmonic Minor (One-Octave)", "B Melodic Minor (One-Octave)", "F Major (One-Octave)", "D Harmonic Minor (One-Octave)", "D Melodic Minor (One-Octave)"]},
            "Tremolando Scales": {"Weight": 0.50, "items": ["G Major (Two-Octaves)", "E Harmonic Minor (Two-Octaves)", "E Melodic Minor (Two-Octaves)", "D Major (One-Octave)", "B Harmonic Minor (One-Octave)", "B Melodic Minor (One-Octave)", "F Major (One-Octave)", "D Harmonic Minor (One-Octave)", "D Melodic Minor (One-Octave)"]},
            "Chromatic Scales": {"Weight": 0.50, "items": ["Starting on D (One-Octave)"]},
            "Arpeggio Patterns": {"Weight": 0.50, "items": ["P-M-I", "P-I-M", "P-A-I", "P-I-A", "P-I-M-I"]},
        },
    },
    "Vprep": {
        "name": "Preparatory Voice",
        "instrument": "Voice",
        "repertoire": [
            {"label": "Selection 1", "points": 35, "memory_points": 0},
            {"label": "Selection 2", "points": 35, "memory_points": 0},
        ],
        "sections": {
            "Major Exercises": {"Weight": 5.0, "items": ["Major Pentascale", "Major Triad"]},
        },
    },
    "PprepA": {
        "name": "Preparatory A Piano",
        "instrument": "Piano",
        "repertoire": [
            {"label": "Selection 1", "points": 20, "memory_points": 2},
            {"label": "Selection 2", "points": 20, "memory_points": 2},
            {"label": "Selection 3", "points": 20, "memory_points": 2},
        ],
        "sections": {
            "Pentascales": {"Weight": 2.8, "items": ["C Major", "G Major", "D Major", "A Minor"]},
            "C Major Triad Sequences": {"Weight": 1.4, "items": ["Broken", "Blocked"]},
        },
    },
    "PprepB": {
        "name": "Preparatory B Piano",
        "instrument": "Piano",
        "repertoire": [
            {"label": "Selection 1", "points": 20, "memory_points": 2},
            {"label": "Selection 2", "points": 20, "memory_points": 2},
            {"label": "Selection 3", "points": 20, "memory_points": 2},
        ],
        "sections": {
            "Pentascales": {"Weight": 28/17, "items": ["D Major", "A Major", "F Major", "E Minor", "D Minor"]},
            "One-Octave Scales": {"Weight": 14/17, "items": ["C Major", "G Major", "A Minor", "C Major Contrary Motion"]},
            "Tonic Triad Sequences": {"Weight": 14/17, "items": ["C Major", "G Major", "A Minor"]},
        },
    },
    "P1": {
        "name": "Level 1 Piano",
        "instrument": "Piano",
        "repertoire": [
            {"label": "List A - Baroque & Classical", "points": 16, "memory_points": 2},
            {"label": "List B - Romantic, 20th & 21st Century", "points": 18, "memory_points": 2},
            {"label": "List C - Inventions", "points": 16, "memory_points": 2},
            {"label": "Etude", "points": 12, "memory_points": 0},
        ],
        "sections": {
            "Two-Octave Scales": {"Weight": 12/23, "items": ["C Major", "A Natural Minor", "A Harmonic Minor", "G Major", "E Natural Minor", "E Harmonic Minor", "F Major", "D Natural Minor", "D Harmonic Minor", "C Major Contrary Motion"]},
            "Chromatic Scale": {"Weight": 12/23, "items": ["Starting on C"]},
            "Tonic Triad Sequences": {"Weight": 24/23, "items": ["C Major", "A Minor", "G Major", "E Minor", "F Major", "D Minor"]},
        },
    },
}


comment_codes = {
    "Accuracy": {
        "mn": "Missed note",
        "wn": "Wrong note",
        "wr": "Wrong rhythm",
        "ur": "Uneven rhythm",
        "hs": "Hesitation",
        "st": "Stopped / restarted",
        "ga": "Good accuracy",
    },
    "Tempo & Pulse": {
        "ts": "Tempo too slow",
        "tf": "Tempo too fast",
        "ru": "Rushing",
        "dr": "Dragging",
        "sp": "Unsteady pulse",
        "gt": "Good, steady tempo",
    },
    "Dynamics": {
        "nd": "Missed dynamic marking",
        "fd": "Flat dynamics (little contrast)",
        "cr": "Crescendo/diminuendo not shaped",
        "gd": "Good dynamics",
    },
    "Articulation & Touch": {
        "ar": "Articulation not observed",
        "ls": "Legato/staccato unclear",
        "ac": "Missed accent",
        "gr": "Good articulation",
    },
    "Phrasing & Musicality": {
        "ph": "Phrase not shaped",
        "bp": "Broken phrase",
        "rt": "Ritardando/fermata missed",
        "gp": "Good phrasing",
        "gm": "Musical / expressive moment",
    },
    "Tone & Technique": {
        "bl": "Unbalanced (melody covered by accompaniment)",
        "tx": "Tension / posture issue",
        "gn": "Good tone",
    },
    "Piano": {
        "pd": "Pedal blurred / mistimed",
    },
    "Guitar": {
        "bz": "Buzzed or muted note",
        "fs": "Squeaky or noisy shift",
        "rh": "Right-hand fingering (p-i-m-a) slip",
    },
    "Voice": {
        "pi": "Pitch / intonation issue",
        "br": "Breath in the wrong place",
        "dc": "Unclear diction",
    },
    "Memory & Presentation": {
        "ms": "Memory slip",
        "lk": "Looked at the music",
        "gc": "Confident presentation",
        "rc": "Strong recovery after a slip",
    },
}
