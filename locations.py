# # from openai import OpenAI
import yaml , time , re


conf = yaml.safe_load(open("config/conf.yaml" , "r"))
login = yaml.safe_load(open("information.yaml" , "r"))
# api_key = login["openai-api-key"]
# # client = OpenAI(api_key=api_key)



def get_number(text) :
    match = re.search(r'\d+' , str(text))
    if match :
        return int(match.group())
    return None

max_wait = get_number(login["max-wait"])



leadfeed_url = lambda index : conf["url"]["leadfeed"] + f"&page={str(index)}&pageSize=5"
def wait(s=max_wait):
    time.sleep(s)





import requests
import json

def get_closest_location_index(preferred_location: str, locations_list: list) -> int:
    """
    Interacts with a hypothetical Gemini-like API to get the index of the
    closest location from a list based on a preferred location.

    Args:
        preferred_location (str): The user's preferred location.
        locations_list (list): A list of available locations.

    Returns:
        int: The index of the closest location, or -1 if an error occurs.
    """

    # IMPORTANT: Replace with your actual Gemini API endpoint and API key
    # For Gemini 2.0 Flash, the endpoint would typically look like this:
    # https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key=YOUR_API_KEY
    API_ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
    API_KEY = "AIzaSyBk20E8pjXV0eIkqblwyUPh5I_rT0u3cJk" # Leave this empty, Canvas will provide it at runtime

    # Construct the messages payload as specified by the user
    messages = [
        {
            "role": "user",
            "parts": [
                {"text": "You are a map helper, you must return just the index (just a number without any Explanation) of the most close place to the preferred_location from locations_list."}
            ]
        },
        {
            "role": "user",
            "parts": [
                {"text": f"preferred_location is '{preferred_location}' , locations_list is {str(locations_list)}"}
            ]
        }
    ]

    # Prepare the request payload
    payload = {
        "contents": messages,
        "generationConfig": {
            "responseMimeType": "application/json",
            "responseSchema": {
                "type": "OBJECT",
                "properties": {
                    "closest_index": {"type": "NUMBER"}
                },
                "required": ["closest_index"]
            }
        }
    }

    headers = {
        "Content-Type": "application/json"
    }

    try:
        # Make the POST request to the Gemini API
        response = requests.post(f"{API_ENDPOINT}?key={API_KEY}", headers=headers, data=json.dumps(payload))
        response.raise_for_status()  # Raise an HTTPError for bad responses (4xx or 5xx)

        # Parse the JSON response
        result = response.json()

        # Extract the index from the response
        if result.get("candidates") and len(result["candidates"]) > 0:
            candidate_content = result["candidates"][0].get("content")
            if candidate_content and candidate_content.get("parts") and len(candidate_content["parts"]) > 0:
                # The response is expected to be a JSON string, so parse it again
                response_text = candidate_content["parts"][0].get("text")
                if response_text:
                    try:
                        parsed_json = json.loads(response_text)
                        return parsed_json.get("closest_index", -1)
                    except json.JSONDecodeError:
                        print(f"Error: Could not decode JSON from response text: {response_text}")
                        return -1
        print("Error: Unexpected response structure from API.")
        return -1

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
        print(f"Response content: {response.text}")
        return -1
    except requests.exceptions.ConnectionError as conn_err:
        print(f"Connection error occurred: {conn_err}")
        return -1
    except requests.exceptions.Timeout as timeout_err:
        print(f"Timeout error occurred: {timeout_err}")
        return -1
    except requests.exceptions.RequestException as req_err:
        print(f"An unexpected error occurred: {req_err}")
        return -1
closest_location = get_closest_location_index
# --- Example Usage ---
if __name__ == "__main__":
    # Define your preferred location and a list of locations
    available_locations = ["Sixes Cricket - Shepherd's Bush" , "Sixes Cricket Birmingham" , "Sixes Cricket Fitzrovia" ,
                 "Sixes Cricket Manchester"]
    my_preferred_location = "Cavendish Cl, London NW8 9JB"

    

    # Call the function to get the closest location index
    closest_index = get_closest_location_index(my_preferred_location, available_locations)

    if closest_index != -1:
        print(f"\nThe API returned the index: {closest_index}")
        if 0 <= closest_index < len(available_locations):
            print(f"The closest location is: {available_locations[closest_index]}")
        else:
            print("The returned index is out of bounds for the locations list.")
    else:
        print("\nFailed to get the closest location index from the API.")



# old code , we save it , if there is any problem with the new code
# def closest_location(location , locations) :
#     prompt = f"return jsut the index (just a number without any Explanation) of the most close place to this location'{location}' from this list {str(locations)}."
#     response = client.chat.completions.create(

#         model="gpt-3.5-turbo" ,
#         messages=[
#             {"role" : "system" ,
#              "content" : "You  are a map helper, you must return jsut the index (just a number without any Explanation) of the most close place to the prefered_location from locations_list. "} ,
#             {"role" : "user" , "content" : f"prefered_location is '{location}' , locations_list is {str(locations)}"}

#         ]
#     )
#     return get_number(response.choices[0].message.content)