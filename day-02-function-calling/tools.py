EXTRACT_DOCUMENT_TOOL = {
    "type": "function",
    "function": {
        "name": "extract_document",
        "description": "Extract structured information from text",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "Person's name",
                },
                "date": {
                    "type": "string",
                    "description": "Date in YYYY-MM-DD format",
                },
                "amount": {
                    "type": "number",
                    "description": "Payment amount",
                },
            },
            "required": ["name", "date", "amount"],
        },
    },
}