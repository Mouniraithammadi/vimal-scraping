import openai

openai.api_key = api_key


def closest_location(location):
    prompt = f"return jsut the index of the most close place to this location'{location}' from this list {str(locations)}."
    response = openai.Completion.create(
        engine="gpt-3.5-turbo",  # Use a cheaper model like gpt-3.5-turbo
        prompt=prompt,
        max_tokens=5
    )

    return response.choices[0].text.strip()


# Example usage:
locations = ["Sixes Cricket - Shepherd's Bush", "Sixes Cricket Birmingham", "Sixes Cricket Fitzrovia",
             "Sixes Cricket Manchester"]
preferred_location = "Cavendish Cl, London NW8 9JB"
closest_index = closest_location(preferred_location)
print(f"The closest location is at index: {closest_index}")
