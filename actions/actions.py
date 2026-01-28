# This files contains your custom actions which can be used to run
# custom Python code.
#
# See this guide on how to implement these action:
# https://rasa.com/docs/rasa/custom-actions


# This is a simple example for a custom action which utters "Hello World!"
import os
import requests
from dotenv import load_dotenv
from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

load_dotenv()


class fetch_weather(Action):
    def name(self):
        return "action_weather_report"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        api_key = os.environ.get("API_KEY")
        city = tracker.get_slot("location")

        if not city:
            dispatcher.utter_message("I need a location or city to check for weather.")
            return []
        city = city.strip()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        try:
            response = requests.get(url).json()

            if str(response.get("cod")) != "200":
                dispatcher.utter_message(
                    f"Sorry, couldn't find the weather for {city}."
                )
                return []
            else:
                desc = response["weather"][0]["description"]
                temp = response["main"]["temp"]
                msg = f"In {city.capitalize()}, weather is {desc} and the tempetature is {temp}"
                dispatcher.utter_message(text=msg)
        except Exception as e:
            dispatcher.utter_message(text="Trouble connecting to server.")

        return []
