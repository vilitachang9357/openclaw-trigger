import os, json
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

def need(k: str) -> str:
    v = os.environ.get(k)
    if not v:
        raise RuntimeError(f"Missing env var: {k}")
    return v

def main():
    raw = need("GOOGLE_SERVICE_ACCOUNT_JSON")
    spreadsheet_id = need("SPREADSHEET_ID")
    sheet_range = os.environ.get("SHEET_RANGE", "pipeline!A:Z")

    info = json.loads(raw)
    scopes = ["https://www.googleapis.com/auth/spreadsheets.readonly"]
    creds = Credentials.from_service_account_info(info, scopes=scopes)

    service = build("sheets", "v4", credentials=creds)
    resp = service.spreadsheets().values().get(
        spreadsheetId=spreadsheet_id,
        range=sheet_range
    ).execute()

    values = resp.get("values", [])
    print(f"[OK] Rows: {len(values)}")
    for row in values[:10]:
        print(row)

if __name__ == "__main__":
    main()
