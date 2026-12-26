"""Writes the fictional, AI-assisted issue dataset to data/issues_dataset.csv.

Texts separated by "|" on one line describe the same problem (one group),
so they always land in the same split.
"""
import csv
from pathlib import Path

DATA = {
"bug": """
Login button does nothing when clicked|Clicking the sign in button has no effect
App crashes when uploading a large file|Uploading a big attachment makes the application close
Password reset email is never sent|No message arrives after requesting a new password
Wrong total shown in the monthly report
Saved changes disappear after refreshing the page|Edits are lost when I reload
Dates are displayed one day earlier than entered
Search returns an error page for names with apostrophes
Delete button removes the wrong record
User is logged out immediately after signing in
Export produces an empty CSV file
Profile picture appears upside down
Form accepts a negative quantity and then fails
Notification badge stays visible after reading all messages
Dropdown menu is cut off on small screens
Duplicate entries are created when I double click save
Server returns 500 when the title contains emoji
Dark mode makes button labels invisible
Sorting by priority puts low items first
Link in the confirmation message leads to a missing page
Checkbox state is not kept after editing
Calendar skips the last day of February
Copy to clipboard copies the previous value
The back button shows a blank screen
Error message appears even though the save succeeded
""",
"feature": """
Add a dark theme option|Please provide a night mode for the interface
Allow exporting issues to PDF|It would be nice to download the list as a PDF
Support signing in with a GitHub account
Add the ability to assign an issue to a team member
Please let users attach screenshots to a report
We need email notifications when a status changes
Add a due date field to each issue
Allow bulk closing of several issues at once
Provide a keyboard shortcut for creating a new issue
It would help to have comments on issues
Add an Arabic language option
Let me save my favourite filters
Introduce tags so issues can be grouped by module
Offer a dashboard with charts of open issues
Add a button to reopen closed issues
Allow users to follow an issue they care about
Please support markdown formatting in descriptions
Add an option to print a single issue
Let administrators create custom priority levels
Provide a public API key for integrations
Add a history view showing who changed what
Include an undo option after deleting
Allow importing issues from a spreadsheet
Show an avatar next to each reporter
""",
"performance": """
The issue list takes ten seconds to load|Opening the list of issues is extremely slow
Search is very slow with many records|Finding a keyword takes forever
The application uses too much memory after an hour
Saving a form takes more than five seconds
The page freezes while the report is being generated
First request after a break takes almost a minute
CPU usage stays at full while the app is idle
Typing in the description box lags badly
Images make the detail page load slowly on mobile
Filtering by status times out for large projects
The server slows down when several users sign in together
Exporting a thousand rows takes several minutes
Database queries run once for every row in the table
Scrolling through the list is jerky
The dashboard downloads far more data than it shows
Startup time has doubled since the last release
Response time grows steadily the longer the server runs
Uploading small files is unreasonably slow
The browser tab becomes unresponsive with long lists
Battery drains quickly while the page is open
Charts take a long time to draw
The same resource is requested again and again causing delay
Login takes twenty seconds during busy hours
Pagination is sluggish on the last pages
""",
"documentation": """
The setup guide is missing the database step|Installation instructions do not explain how to create the database
README has a broken link to the API reference|The link to the API docs in the readme does not work
Explain how to run the tests
The API examples show an outdated field name
Add instructions for deploying to the hosting service
The meaning of each status is not described anywhere
There is a spelling mistake in the user guide
Environment variables are not listed in the docs
The architecture diagram does not match the code
Document the error codes returned by the endpoints
The contribution guide does not mention the branch naming rule
Screenshots in the manual show the old design
No explanation of how priority is supposed to be chosen
The changelog has not been updated for the last version
Instructions assume Linux and do not cover Windows
The license file is missing from the repository
Describe the data model in the developer notes
The tutorial command fails because a package is not mentioned
Add a frequently asked questions page
Code comments in the validation module are misleading
The docs do not say which Python version is required
Explain where log files are written
The quick start section is confusing for new users
Sample request in the guide is not valid JSON
""",
}


def main():
    target = Path(__file__).parent.parent / "data" / "issues_dataset.csv"
    number = group = 0
    with open(target, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "group", "category", "text"])
        for category, block in DATA.items():
            for line in block.strip().splitlines():
                group += 1
                for text in line.split("|"):
                    number += 1
                    writer.writerow([number, group, category, text.strip()])
    print(f"{number} rows in {group} groups -> {target}")


if __name__ == "__main__":
    main()
