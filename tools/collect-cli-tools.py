#!/usr/bin/env python3
"""批量收集各平台的 CLI 工具仓库（GitHub 搜索 API，经 gh CLI 鉴权）。

输出: data/tools.json  { platform: [ {name, repo, url, desc, stars, lang, archived} ] }
用法: python3 tools/collect-cli-tools.py [--min-stars 0] [--refresh]
  --refresh  忽略缓存重新查询（默认复用 .cache/search/*.json，避免浪费搜索配额）
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache" / "search"
OUT = ROOT / "data" / "tools.json"

# 每平台一组查询；"general" 是跨平台的通用下载/发布工具
QUERIES = {
    "bilibili": ["bilibili cli", "bilibili downloader", "bilibili terminal", "bilibili tui", "b站 下载", "b站 命令行", "bilibili danmaku", "bilili", "yutto", "BBDown"],
    "douyin": ["douyin downloader", "douyin cli", "抖音 下载", "抖音 爬虫", "douyin tiktok downloader", "TikTokDownloader"],
    "kuaishou": ["kuaishou downloader", "快手 下载", "kuaishou cli", "kuaishou 爬虫", "kuaishou video", "快手 视频", "kuaishou spider", "kuaishou api"],
    "xiaohongshu": ["xiaohongshu downloader", "xiaohongshu cli", "小红书 下载", "小红书 爬虫", "xhs downloader", "redbook cli"],
    "youtube": ["youtube downloader cli", "youtube upload cli", "yt-dlp", "youtube-dl", "youtube transcript cli", "youtube terminal", "ytmusic cli", "youtube subtitle"],
    "x": ["twitter cli", "twitter terminal client", "tweet cli", "twitter downloader", "x.com cli", "nitter cli", "twscrape"],
    "general": ["video downloader cli", "social media downloader", "media downloader command line", "streamlink", "you-get", "gallery-dl", "ffmpeg wrapper cli", "live stream recorder cli", "hls downloader cli", "video compressor cli"],
}

# “像 CLI”的证据
CLI_HINTS = ["cli", "command-line", "command line", "命令行", "terminal", "tui", "downloader", "下载器", "下载", "爬虫", "crawler", "scraper", "scrape", "spider", "工具", "batch", "批量"]

PLATFORM_KEYS = {
    "bilibili": lambda full, desc: "bili" in full or "b站" in desc or "bilibili" in desc or "哔哩" in desc,
    "douyin": lambda full, desc: "douyin" in full or "tiktok" in full or "抖音" in desc or "douyin" in desc or "tiktok" in desc,
    "kuaishou": lambda full, desc: "kuaishou" in full or "快手" in desc or "kuaishou" in desc or "ks-" in full,
    "xiaohongshu": lambda full, desc: "xhs" in full or "xiaohongshu" in full or "redbook" in full or "rednote" in full or "小红书" in desc or "xiaohongshu" in desc or "rednote" in desc,
    "youtube": lambda full, desc: "youtube" in full or "yt-" in full or "ytdl" in full or "youtube" in desc or "yt-dlp" in desc or "ytdl" in desc,
    "x": lambda full, desc: "twitter" in full or "tweet" in full or "twscrape" in full or "twitter" in desc or "tweet" in desc or " x.com" in f" {desc}" or "twitter/x" in desc,
}


def gh_search(q: str, limit: int, refresh: bool) -> list:
    CACHE.mkdir(parents=True, exist_ok=True)
    key = "".join(c if c.isalnum() else "_" for c in q)[:120]
    f = CACHE / f"{key}.json"
    if f.exists() and not refresh:
        return json.loads(f.read_text(encoding="utf-8"))
    cmd = ["gh", "search", "repos", q, "--limit", str(limit),
           "--json", "fullName,description,stargazersCount,language,url,isFork"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"  ! {q}: {r.stderr.strip()[:120]}", file=sys.stderr)
        return []
    data = json.loads(r.stdout or "[]")
    f.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    time.sleep(2.2)  # 搜索 API 每分钟 30 次
    return data


def looks_like_cli(item: dict) -> bool:
    text = f"{item.get('fullName', '')} {item.get('description') or ''}".lower()
    return any(h in text for h in CLI_HINTS)


STOP = {"cli", "api", "download", "downloader", "tool", "tools", "app", "client", "bot", "script", "the", "for", "and", "with", "from", "video", "videos"}


def platform_relevant(platform: str, item: dict) -> bool:
    """平台专属列表只收“名字或描述真的提到该平台”的仓库；通用列表不做限制。"""
    if platform == "general":
        return True
    full = item["fullName"].lower()
    desc = (item.get("description") or "").lower()
    hits = PLATFORM_KEYS[platform](full, desc)
    return hits


def main() -> int:
    refresh = "--refresh" in sys.argv
    min_stars = 0
    if "--min-stars" in sys.argv:
        min_stars = int(sys.argv[sys.argv.index("--min-stars") + 1])

    result: dict[str, list] = {}
    seen: set[str] = set()
    for platform, queries in QUERIES.items():
        items = []
        for q in queries:
            got = gh_search(q, 100, refresh)
            kept = 0
            for it in got:
                name = it["fullName"]
                if name in seen or it.get("isFork"):
                    continue
                if (it.get("stargazersCount") or 0) < min_stars or not looks_like_cli(it) or not platform_relevant(platform, it):
                    continue
                seen.add(name)
                items.append({
                    "name": name.split("/")[1],
                    "repo": name,
                    "url": it.get("url") or f"https://github.com/{name}",
                    "desc": (it.get("description") or "").strip(),
                    "stars": it.get("stargazersCount") or 0,
                    "lang": it.get("language") or "",
                })
                kept += 1
            print(f"{platform:12s} {q:35.35s} -> {kept}/{len(got)}", file=sys.stderr)
        items.sort(key=lambda x: -x["stars"])
        result[platform] = items

    total = sum(len(v) for v in result.values())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"total": total, "per_platform": {k: len(v) for k, v in result.items()}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
