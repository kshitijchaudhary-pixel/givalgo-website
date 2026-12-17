# Funder preview request form

The form at the bottom of **givalgo.ai/for/nonprofits/** asks for a name, an
organization and a work email. Each request lands in a Google Sheet and sends
a notification email, so we can build and send the five-foundation preview.

| File | What it is |
|---|---|
| `build/build.py` | The page and the form (`NP_ENDPOINT` holds the web app URL) |
| `build/nonprofits/requests.gs` | Google Apps Script. It stores each request and emails us. |

```
form ──POST──▶ Apps Script ──▶ "Requests" tab + notification email
```

## Setting it up (one time, about 10 minutes)

1. **Create the sheet.** In Google Drive, create a spreadsheet called
   *Funder preview requests* and share it with whoever sends the previews.
2. **Add the script.** In the sheet, open **Extensions → Apps Script**, replace
   the stub with all of `build/nonprofits/requests.gs`, and save. `NOTIFY`
   lists who is emailed about each request.
3. **Deploy it as a web app.** Click **Deploy → New deployment**, choose the
   type **Web app**, and set *Execute as:* **Me** and *Who has access:*
   **Anyone**. Click **Deploy**, authorize when asked, and copy the **Web app
   URL**. It ends in `/exec`.
4. **Connect the form.** In `build/build.py`, set `NP_ENDPOINT` to that URL,
   run `python3 build/build.py`, then commit and merge.
5. **Test for real.** Submit the form on the live page, and check that the row
   appears on the **Requests** tab and the notification email arrives. Delete
   the test row.

Until `NP_ENDPOINT` is set, the form tells the visitor it isn't connected and
gives our email address instead. Don't take the page live in that state.

> If you change `requests.gs` later, go to **Deploy → Manage deployments →
> Edit → Version: New version**. That keeps the same `/exec` URL.

The helper functions follow `build/bbcon/leads.gs`; check there first if one
needs fixing.
