# jellyfin_search

`jellyfin_search` is a small command-line script for searching a Jellyfin movie library by title and printing the matching results in a table.

For each match, it shows:

- movie name
- file path in the library
- Jellyfin item ID

## What the script does

On each run, the script:

1. reads Jellyfin connection settings from environment variables
2. looks up the configured Jellyfin user
3. searches Jellyfin for movie items matching the provided name
4. fetches details for each result
5. prints the results with `rich`

## Requirements

- Python 3
- access to a Jellyfin server
- a Jellyfin API token

Install dependencies with:

```bash
pip install -r requirements.txt
```

## Environment variables

The script expects these variables:

- `JELLYFIN_HOST`
- `JELLYFIN_API_TOKEN`
- `JELLYFIN_USER`

Example:

```bash
export JELLYFIN_HOST="https://jellyfin.example.com"
export JELLYFIN_API_TOKEN="your_api_token"
export JELLYFIN_USER="your_username"
```

## Running the script

Run it with a movie name:

```bash
python jellyfin_search.py --name "Alien"
```

Or run it without `--name` and let it prompt you:

```bash
python jellyfin_search.py
```

## Example output

The script prints a table similar to this:

```text
Movie results for "Alien"
+----------------+-------------------------------------------+------------------+
| Name           | Path                                      | ID               |
+----------------+-------------------------------------------+------------------+
| Alien          | /media/movies/Alien (1979)/Alien.mkv      | abc123           |
| Aliens         | /media/movies/Aliens (1986)/Aliens.mkv    | def456           |
+----------------+-------------------------------------------+------------------+
```

## Notes

- The search is limited to Jellyfin items with `media="Movie"`.
- The script uses both direct HTTP requests and `jellyfin-apiclient-python`.
- HTTP requests are made with SSL verification disabled, and SSL warnings are suppressed in the current implementation.
- If the environment variables are missing or incorrect, the script will fail at runtime.

## Project layout

- [jellyfin_search.py](/Users/sean/PycharmProjects/git_projects/jellyfin_search/jellyfin_search.py): main script
- [requirements.txt](/Users/sean/PycharmProjects/git_projects/jellyfin_search/requirements.txt): Python dependencies
