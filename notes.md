
# Notes

- Fixed city normalization using case-insensitive comparison.
- Fixed experience parsing to select the minimum year value.
- Fixed duplicate detection using normalized keys.
- Added search functionality with city and role filters.
- Added fresher-only filtering.
- Sorted jobs by posting date, newest first.
- Created a Flask GET /jobs API endpoint.
- Kept the original tests unchanged.
- Replaced the incorrect experience and duplicate handling logic.
