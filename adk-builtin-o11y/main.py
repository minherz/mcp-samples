import os
from google.adk.cli.fast_api import get_fast_api_app
from fastapi import FastAPI

import logging

logger = logging.getLogger(__name__)

# Discover the `weather_agent` directory in current working dir
AGENT_DIR = os.path.dirname(os.path.abspath(__file__))

# Create FastAPI app with enabled cloud tracing
app: FastAPI = get_fast_api_app(
    agents_dir=AGENT_DIR,
    web=True,
    # trace_to_cloud=True,
)

app.title = "weather-agent"
app.description = "A simple interface to get weather for a place of interest."


logger.info(f'Agent dir is set to ${AGENT_DIR}')
logger.info(f'Environment:\n{os.environ}')

all_entries = os.listdir('.')
logger.info(f'files in the "current" directory:\nf{all_entries}')
all_entries = os.listdir(AGENT_DIR)
logger.info(f'files in f{AGENT_DIR}:\nf{all_entries}')

# Main execution
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=os.environ.get("PORT", "8080"))