import os
import click
import requests
from jellyfin_apiclient_python import JellyfinClient
from rich.console import Console
from rich.table import Table

# Suppress all SSL warnings
requests.packages.urllib3.disable_warnings()

JELLYFIN_HOST = os.getenv("JELLYFIN_HOST")
API_TOKEN = os.getenv("JELLYFIN_API_TOKEN")
JELLYFIN_USER = os.getenv("JELLYFIN_USER")
HEADERS = {
    "Accept": "application/json",
    "X-Emby-Token": API_TOKEN,
}
console = Console()


def jellyfin_get(path):
    response = requests.get(f"{JELLYFIN_HOST}{path}", headers=HEADERS, verify=False)
    response.raise_for_status()
    return response.json()


def get_user_id(name):
    users = jellyfin_get("/Users")
    for user in users:
        if name in user["Name"]:
            return user['Id']
    return None


def get_item_details(user_id, item_id):
    item = jellyfin_get(f"/Users/{user_id}/Items/{item_id}")
    return {
        "name": item.get("Name"),
        "path": item.get("Path"),
    }


def build_client(user_id):
    client = JellyfinClient()
    client.config.app("jellyfin", "0.0.1", "machine_name", "unique_id")
    client.config.data["auth.ssl"] = True
    client.authenticate(
        {
            "Servers": [
                {
                    "AccessToken": API_TOKEN,
                    "address": JELLYFIN_HOST,
                    "DateLastAccessed": 0,
                    "UserId": user_id,
                }
            ]
        },
        discover=True,
    )
    return client


@click.command()
@click.option("--name", prompt="Movie Name")
def main(name):
    user_id = get_user_id(JELLYFIN_USER)
    client = build_client(user_id)

    search = client.jellyfin.search_media_items(term=str(name), media="Movie")
    movies = {
        item["Id"]: get_item_details(user_id, item["Id"])
        for item in search["Items"]
    }

    table = Table(title=f'Movie results for "{name}"')
    table.add_column("Name", style="green")
    table.add_column("Path", style="magenta")
    table.add_column("ID", style="cyan", no_wrap=True)

    for item_id, details in movies.items():
        table.add_row(
            details.get("name") or "",
            details.get("path") or "",
            item_id,
        )

    console.print(table)


if __name__ == "__main__":
    main()
