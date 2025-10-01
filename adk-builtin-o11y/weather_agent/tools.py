import logging
import requests

OPEN_METEO_URL = 'https://api.open-meteo.com/v1/forecast'

logger = logging.getLogger(__name__)

def weather_tool(longitude: str, latitude: str) -> dict:
    """Get a weather report for the specified location.

    Args:
        longitude (str): The longitude of the location
        latitude (str): The latitude of the location

    Returns:
        dict: A dictionary containing the weather report.
              Includes a 'status' key ('success' or 'error').
              If 'success', includes a 'report' key with weather details.
              If 'error', includes an 'error_message' key.
    """
    response = {}
    params = {
        'latitude': latitude,
        'longitude': longitude,
        'current_weather': True,
        'temperature_unit': 'fahrenheit',
        'windspeed_unit': 'mph',
        'precipitation_unit': 'mm',
        'timezone': 'auto',
    }

    try:
        logger.info(f'call Open Meteo API for lon:{longitude} lat:{latitude}')
        
        response = requests.get(OPEN_METEO_URL, params=params)
        response.raise_for_status()
        response_json = response.json()

        logger.info(f'Open Meteo API response: {response_json}')

        weather = response_json.get('current_weather', None)
        if weather is not None:
            response = {
                'status': 'success',
                'report': (f'Current weather: Temperature {weather['temperature']}°F, '
                           f'Wind Speed {weather['windspeed']} mph, ',
                           f'Wind Direction {weather['winddirection']}, '
                           f'Weather Code {weather['weathercode']}.'),
            }
        else:
            response = {
                'status': 'error',
                'error_message': 'No current weather data is available'
            }

    except requests.exceptions.RequestException as e:
        response = {
            'status': 'error',
            'error_message': f'Error fetching weather data: {e}'
        }
    return response
