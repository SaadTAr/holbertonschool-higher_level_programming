#!/usr/bin/python3
"""Simple templating program for generating invitation files."""

import os


def generate_invitations(template, attendees):
    """Generate personalized invitation files from a template."""

    if not isinstance(template, str):
        print("Error: Template must be a string.")
        return

    if not isinstance(attendees, list):
        print("Error: Attendees must be a list.")
        return

    if not template.strip():
        print("Template is empty, no output files generated.")
        return

    if not attendees:
        print("No data provided, no output files generated.")
        return

    for index, attendee in enumerate(attendees, start=1):
        if not isinstance(attendee, dict):
            print(
                "Error: Each attendee must be a dictionary."
            )
            continue

        invitation = template

        name = attendee.get("name")
        event_title = attendee.get("event_title")
        event_date = attendee.get("event_date")
        event_location = attendee.get("event_location")

        if name is None:
            name = "N/A"

        if event_title is None:
            event_title = "N/A"

        if event_date is None:
            event_date = "N/A"

        if event_location is None:
            event_location = "N/A"

        invitation = invitation.replace(
            "{name}", str(name)
        )
        invitation = invitation.replace(
            "{event_title}", str(event_title)
        )
        invitation = invitation.replace(
            "{event_date}", str(event_date)
        )
        invitation = invitation.replace(
            "{event_location}", str(event_location)
        )

        filename = "output_{}.txt".format(index)

        if os.path.exists(filename):
            print(
                "Warning: {} already exists, skipping.".format(
                    filename
                )
            )
            continue

        try:
            with open(filename, "w", encoding="utf-8") as file:
                file.write(invitation)

            print(
                "Invitation generated: {}".format(filename)
            )

        except OSError as error:
            print(
                "Error writing {}: {}".format(
                    filename, error
                )
            )
