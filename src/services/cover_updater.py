import os
import requests
from config import BASE_DIR, GITHUB_USERNAME

def update_cover_images():
    assets_dir = BASE_DIR / "assets"
    assets_dir.mkdir(exist_ok=True)

    images = {
        "stats.svg": f"https://stats.pphat.top/stats?username={GITHUB_USERNAME}&size=large&avatar_mode=radar&data_border_style=frame",
        "graph.svg": f"https://stats.pphat.top/graph?username={GITHUB_USERNAME}&show_background=true&animate=pulse&size=small&show_title=false&show_total_contribution=false",
        "languages.svg": f"https://stats.pphat.top/languages?username={GITHUB_USERNAME}&type=pie&show_info=true&theme=default",
        "icons.svg": "https://stats.pphat.top/icons?name=typescript,javascript,nodejs,nextjs,nuxt,shadcnui,postgresql,drizzle,tailwindcss,laravel,csharp&columns=12&size=small&effect=wave"
    }

    for filename, url in images.items():
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            file_path = assets_dir / filename
            file_path.write_bytes(response.content)
        except Exception as e:
            print(f"Failed to download {filename}: {e}")
