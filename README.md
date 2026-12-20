# Venue Lead Automation

A Selenium workflow for matching a venue lead to a location and preparing a response with a saved template.

## Components

- [browser.py](browser.py) handles the browser session, location picker, template selection, and availability controls.
- [locations.py](locations.py) reads the YAML settings and selects a location. It also contains a Gemini API integration.
- [run.py](run.py) schedules `browser.py` for 08:00 each day using the machine's local clock. The scheduler process must remain running.

## Local setup

Review [requirments.txt](requirments.txt) and install Google Chrome. The original Linux setup uses Google's Debian package on an amd64 system.

```bash
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo apt install ./google-chrome-stable_current_amd64.deb
```

Check the selectors in `config/conf.yaml` and replace the account settings referenced by `information.yaml` with private local values. Use sample lead data and disable message submission while testing location matching. Review the selected venue and template before enabling the daily schedule.

## Check the location match

[locations.py](locations.py) exposes `get_closest_location_index(preferred_location, locations_list)`. It returns a position in the list. If the order of venue options changes, the same index may refer to a different venue.

Test with a fictional lead and a short list of locations. Read the selected label back from the page before enabling submission. If the scheduled job behaves differently from a manual run, check the working directory and local clock used by [run.py](run.py).

---

**Topics** · [python](https://github.com/topics/python) · [selenium](https://github.com/topics/selenium) · [scheduling](https://github.com/topics/scheduling) · [browser-automation](https://github.com/topics/browser-automation) · [yaml](https://github.com/topics/yaml)
