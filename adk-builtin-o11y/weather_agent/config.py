import os

import google.auth
import logging

logger = logging.getLogger(__name__)

# To use AI Studio credentials update location and project ID if you want it fixed:
_, project_id = google.auth.default()

logger.info(f'!!!!!!!! DEBUG --- Identified project ID is "f{project_id}"')
os.environ.setdefault("GOOGLE_CLOUD_PROJECT", project_id)
os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "global")
# To use AI Studio key credentials update location and project ID if you want it fixed:

# To use other LLM API key set the following to "False"
os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "True")

# To use AI Studio or other LLM API key uncomment the following line and set the API Key
# os.environ.setdefault("GOOGLE_API_KEY", "PLACE YOUR KEY HERE")

# Update your model version if needed
os.environ.setdefault("MODEL_ID", "gemini-2.5-flash")
