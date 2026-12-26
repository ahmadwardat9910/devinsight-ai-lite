# Week 04: Web interface

Run the application and open http://127.0.0.1:8000

    pip install -r requirements.txt
    uvicorn devinsight.api:app --app-dir src --reload

Pages: issue list with search and filters, create/edit form, details with status
change and delete. The server validates every form with the same rules as the API.
Bootstrap is loaded from a CDN, so styling needs an internet connection.

Known limitation: there is no sign-in yet, so anyone who can reach the application
can change data. Access checks and form (CSRF) protection are not implemented yet.

## Screenshots
![Create](screenshots/create.png)
![Edit](screenshots/edit.png)
![Status](screenshots/status.png)
![Filter](screenshots/filter.png)
