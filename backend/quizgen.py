def get_quiz_data(url):
    QUIZ_DATABASE = {
        "https://en.wikipedia.org/wiki/Python_(programming_language)": {
            "title": "Python (programming language)",
            "summary": "Python is a high-level, interpreted, general-purpose programming language...",
            "key_entities": {
                "people": ["Guido van Rossum"],
                "organizations": ["Python Software Foundation"],
                "locations": ["Netherlands"]
            },
            "sections": ["History", "Design philosophy", "Syntax and semantics", "Libraries", "Community"],
            "quiz": [
                {
                    "question": "Who created the Python programming language?",
                    "options": [
                        "Guido van Rossum",
                        "James Gosling",
                        "Dennis Ritchie",
                        "Bjarne Stroustrup"
                    ],
                    "answer": "Guido van Rossum",
                    "difficulty": "easy",
                    "explanation": "Mentioned in the 'History' section."
                },
                {
                    "question": "What is a key feature of Python's syntax?",
                    "options": [
                        "Curly brackets for code blocks",
                        "Significant indentation",
                        "Use of semicolons",
                        "Strong typing"
                    ],
                    "answer": "Significant indentation",
                    "difficulty": "medium",
                    "explanation": "Found in the 'Design philosophy' section."
                }
            ],
            "related_topics": [
                "Programming languages",
                "Software development",
                "Code readability"
            ]
        },
        "https://en.wikipedia.org/wiki/Alan_Turing": {
            "title": "Alan Turing",
            "summary": "Alan Turing was a British mathematician and computer scientist...",
            "key_entities": {
                "people": ["Alan Turing", "Alonzo Church"],
                "organizations": ["University of Cambridge", "Bletchley Park"],
                "locations": ["United Kingdom"]
            },
            "sections": ["Early life", "World War II", "Legacy"],
            "quiz": [
                {
                    "question": "Where did Alan Turing study?",
                    "options": [
                        "Harvard University",
                        "Cambridge University",
                        "Oxford University",
                        "Princeton University"
                    ],
                    "answer": "Cambridge University",
                    "difficulty": "easy",
                    "explanation": "Mentioned in the 'Early life' section."
                },
                {
                    "question": "What was Alan Turing's main contribution during World War II?",
                    "options": [
                        "Atomic research",
                        "Breaking the Enigma code",
                        "Inventing radar",
                        "Developing jet engines"
                    ],
                    "answer": "Breaking the Enigma code",
                    "difficulty": "medium",
                    "explanation": "Detailed in the 'World War II' section."
                }
            ],
            "related_topics": [
                "Cryptography",
                "Enigma machine",
                "Computer science history"
            ]
        },
        "https://en.wikipedia.org/wiki/Artificial_intelligence": {
            "title": "Artificial Intelligence",
            "summary": "Artificial intelligence is intelligence demonstrated by machines...",
            "key_entities": {
                "people": ["John McCarthy", "Alan Turing"],
                "organizations": ["MIT", "Stanford University"],
                "locations": ["United States", "United Kingdom"]
            },
            "sections": ["History", "Applications", "Ethics", "Related fields"],
            "quiz": [
                {
                    "question": "What is Artificial Intelligence?",
                    "options": [
                        "Science of computers",
                        "Simulation of human intelligence by machines",
                        "Designing electrical circuits",
                        "Mathematical optimization"
                    ],
                    "answer": "Simulation of human intelligence by machines",
                    "difficulty": "easy",
                    "explanation": "Core definition from the article."
                },
                {
                    "question": "What is the Turing Test?",
                    "options": [
                        "A test for human intelligence",
                        "A test for machine intelligence",
                        "A programming exam",
                        "A mathematical puzzle"
                    ],
                    "answer": "A test for machine intelligence",
                    "difficulty": "medium",
                    "explanation": "Described in the 'History' section."
                }
            ],
            "related_topics": [
                "Machine learning",
                "Robotics",
                "Turing test"
            ]
        },
        "https://en.wikipedia.org/wiki/Bletchley_Park": {
            "title": "Bletchley Park",
            "summary": "Bletchley Park was the central site for British codebreakers during WWII.",
            "key_entities": {
                "people": ["Alan Turing", "Dilly Knox"],
                "organizations": ["Government Code and Cypher School"],
                "locations": ["Bletchley Park", "United Kingdom"]
            },
            "sections": ["History", "Role in WWII", "Legacy"],
            "quiz": [
                {
                    "question": "Bletchley Park is best known for?",
                    "options": [
                        "University campus",
                        "World War II codebreaking",
                        "Artificial intelligence lab",
                        "Mathematics research"
                    ],
                    "answer": "World War II codebreaking",
                    "difficulty": "easy",
                    "explanation": "Stated in the article introduction."
                },
                {
                    "question": "Which famous scientist worked at Bletchley Park?",
                    "options": [
                        "Guido van Rossum",
                        "Alan Turing",
                        "James Gosling",
                        "Ada Lovelace"
                    ],
                    "answer": "Alan Turing",
                    "difficulty": "medium",
                    "explanation": "Mentioned in the history section."
                }
            ],
            "related_topics": [
                "Cryptography",
                "World War II",
                "Codebreaking"
            ]
        }
    }
    return QUIZ_DATABASE.get(url, {
        "title": "Unknown topic",
        "summary": "No matching Wikipedia article found.",
        "key_entities": {},
        "sections": [],
        "quiz": [],
        "related_topics": []
    })
