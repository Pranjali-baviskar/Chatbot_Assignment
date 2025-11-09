steps = [
    {
        "id": "name", "question": "What's your fullname?",
        "validate": lambda x: len(x.strip())>=2,
        "error": "Name must be at least 2 charcters"
    },
    {"id": "age", "question": "How old are you?",
     "validate": lambda v: v.isdigit() and 13 <= int(v) <= 120,
     "error": "Enter valid age (13–120)."},

    {"id": "email", "question": "What's your email?",
     "validate": lambda v: "@" in v and "." in v,
     "error": "Enter a valid email."},

    {"id": "topics", "question": "Which topics are you interested in? (comma-separated)",
     "validate": lambda v: len(v.strip()) > 0,
     "error": "Choose at least one topic."},

    {"id": "consent", "question": "Do you consent to save this information? (yes/no)",
     "validate": lambda v: v.lower() in ["yes", "y"],
     "error": "You must consent to continue."}
]