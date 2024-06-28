from openai import OpenAI

api_key = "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"
client = OpenAI(api_key=api_key)
import re

def get_number(text):
    match = re.search(r'\d+', text)
    if match:
        return int(match.group())
    return None
def closest_location(location , locations):
    prompt = f"return jsut the index (just a number without any Explanation) of the most close place to this location'{location}' from this list {str(locations)}."
    response = client.chat.completions.create(

            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a map helper, you must return jsut the index (just a number without any Explanation) of the most close place to the prefered_location from locations_list. "},
                {"role": "user", "content": f"prefered_location is '{location}' , locations_list is {str(locations)}"}

            ]
        )
    return get_number(response.choices[0].message.content)


if __name__ == "__main__":
    # Example usage:
    locations = ["Sixes Cricket - Shepherd's Bush", "Sixes Cricket Birmingham", "Sixes Cricket Fitzrovia",
                 "Sixes Cricket Manchester"]
    preferred_location = "Cavendish Cl, London NW8 9JB"
    closest_index = closest_location(preferred_location)
    print(f"The closest location is at index: {closest_index}")
