"""Utility constants and configurations for the ClimateClaw client.

This module contains default configuration values and API endpoint mappings
used throughout the client.
"""

DEFAULT_MAX_RETRIES = 10
DEFAULT_TIMEOUT = 20
DEFAULT_AUTH_TIMEOUT = 30
DEFAULT_READ_TIMEOUT = 200

OPENAPI_SPEC_PATH = "openapi.json"

CLIMATECLAW_API_ENDPOINTS = {
    "ping": "ping",
    "help": "help",
    "chatbots": "availablechatbots",
    "getthread": "getthread",
    "getuserthreads": "getuserthreads",
    "deletethread": "deletethread",
    "newthread": "newthread",
    "setthreadtopic": "setthreadtopic",
    "searchthreads": "searchthreads",
    "streamresponse": "streamresponse",
    "stop": "stop",
    "editthread": "editthread",
    "userfeedback": "userfeedback",
}
