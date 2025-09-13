import requests

channels = {
    "BNT 1": "https://cdn.bnt.bg/hls/bnt1.m3u8",
    "BNT 2": "https://cdn.bnt.bg/hls/bnt2.m3u8",
    "BNT 3": "https://cdn.bnt.bg/hls/bnt3.m3u8",
}

with open("playlist.m3u", "w", encoding="utf-8") as f:
    f.write("#EXTM3U\n")
    for name, url in channels.items():
        try:
            r = requests.head(url, timeout=5)
            if r.status_code == 200:
                f.write(f'#EXTINF:-1 group-title="България",{name}\n{url}\n')
        except:
            print(f"⚠️ {name} не е достъпен в момента")
