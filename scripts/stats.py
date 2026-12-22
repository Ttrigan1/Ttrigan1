"""Render a compact, accessible summary of public GitHub profile statistics."""
FONT = 'font-family="Segoe UI,Helvetica,Arial,sans-serif"'
MONO = 'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"'


def render(data):
    width, height = 1100, 244
    labels = [
        ("contributions", data["total"], "last 12 months"),
        ("current streak", data["current_streak"], "days in a row"),
        ("longest streak", data["longest_streak"], "last 12 months"),
        ("public repos", data["repos"], "owned"),
        ("followers", data["followers"], "GitHub"),
        ("following", data["following"], "GitHub"),
    ]
    tile_width, tile_height, gap = 160, 112, 12
    start_x, start_y = 40, 88
    tiles = []
    for index, (label, value, note) in enumerate(labels):
        x = start_x + index * (tile_width + gap)
        tiles.append(
            f'<g><rect x="{x}" y="{start_y}" width="{tile_width}" height="{tile_height}" rx="14" '
            'fill="#ffffff" fill-opacity=".055" stroke="#ffffff" stroke-opacity=".13"/>'
            f'<text x="{x + 14}" y="{start_y + 29}" {FONT} font-size="12" fill="#b9a6a8">{label}</text>'
            f'<text x="{x + 14}" y="{start_y + 72}" {MONO} font-size="27" font-weight="700" fill="#fff">{value:,}</text>'
            f'<text x="{x + 14}" y="{start_y + 96}" {FONT} font-size="11" fill="#8f777b">{note}</text></g>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">'
        '<title id="title">Tanim’s live GitHub statistics</title>'
        '<desc id="description">GitHub contribution total and streaks for the last 12 months, '
        'plus public repository, follower, and following counts.</desc>'
        '<defs><linearGradient id="panel" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#1b1012"/><stop offset=".58" stop-color="#100c0d"/>'
        '<stop offset="1" stop-color="#09090a"/></linearGradient>'
        '<radialGradient id="glow"><stop offset="0" stop-color="#e34d59" stop-opacity=".2"/>'
        '<stop offset="1" stop-color="#e34d59" stop-opacity="0"/></radialGradient></defs>'
        f'<rect width="{width}" height="{height}" rx="18" fill="url(#panel)"/>'
        f'<ellipse cx="145" cy="0" rx="300" ry="155" fill="url(#glow)"/>'
        f'<text x="40" y="46" {MONO} font-size="13" fill="#e34d59">~/github / live profile</text>'
        f'<text x="{width - 40}" y="46" {FONT} font-size="12" fill="#8f777b" text-anchor="end">'
        'source: GitHub public APIs · public profile data</text>'
        f'{"".join(tiles)}'
        f'<rect x=".75" y=".75" width="{width - 1.5}" height="{height - 1.5}" rx="18" '
        'fill="none" stroke="#ffffff" stroke-opacity=".12" stroke-width="1.5"/>'
        '</svg>'
    )
