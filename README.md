# awesome-cli

> 音视频 / 社交平台相关的命令行工具合集：B站、抖音/TikTok、快手、小红书、YouTube、X。
> 状态标记：✅ 本机实测可用 · 🧪 未实测 · ⚠️ 需要 cookies/登录 · ❌ 已停止维护

## 通用下载器（覆盖绝大多数站点）

| 工具 | 语言 | 平台 | 说明 |
|---|---|---|---|
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Python | B站 ✅ / 抖音 ✅ / 快手 ✅ / 小红书 ✅ / YouTube ✅ / X ✅ | 最全的通用下载器，支持 `--cookies-from-browser chrome` |
| [you-get](https://github.com/soimort/you-get) | Python | B站 / 抖音 / YouTube / 快手 | 老牌通用下载器，维护较慢 |
| [gallery-dl](https://github.com/mikf/gallery-dl) | Python | 小红书 / X / 图片类 | 图片、图集、漫画为主 |
| [streamlink](https://github.com/streamlink/streamlink) | Python | 直播流 | 把直播地址喂给播放器/录制 |

## B站（哔哩哔哩）

| 工具 | 用途 | 说明 |
|---|---|---|
| [BBDown](https://github.com/nilaoda/BBDown) | 下载 | .NET CLI，支持视频、番剧、字幕、弹幕、扫码登录 |
| [bilix](https://github.com/HFrost0/bilix) | 下载 | 异步高速下载，字幕/弹幕 |
| [yutto](https://github.com/yutto-dev/yutto) | 下载 | 基于 yt-dlp 风格的 B站专用下载 |
| [biliup](https://github.com/biliup/biliup) | 上传/直播 | 视频投稿、直播推流/录播 |
| danmaku tools（DanmakuFactory 等） | 弹幕 | 弹幕转 ass/srt |

## 抖音 / TikTok

| 工具 | 用途 | 说明 |
|---|---|---|
| [TikTokDownloader](https://github.com/JoeanAmier/TikTokDownloader) | 下载 | 抖音 + TikTok，CLI 与 WebUI 两种模式 |
| [TikTok-Api](https://github.com/davidteather/TikTok-Api) | API | TikTok 非官方 API 封装，可编程 |
| yt-dlp 抖音 extractor | 下载 | `yt-dlp "https://www.douyin.com/video/..."` |

## 快手

| 工具 | 用途 | 说明 |
|---|---|---|
| yt-dlp | 下载 | 快手 extractor 已内置 |
| [ks-downloader](https://github.com/JoeanAmier/KS-Downloader) | 下载 | 快手作品、直播、评论批量采集 |

## 小红书

| 工具 | 用途 | 说明 |
|---|---|---|
| [redbook](redbook.md)（本机 Skill） | 搜索/阅读/分析/自动化 | 小红书 CLI，见 `redbook.md` |
| [Spider_XHS](https://github.com/cv-cat/Spider_XHS) | 采集 | 笔记、评论、用户数据 |
| [XHS-Downloader](https://github.com/JoeanAmier/XHS-Downloader) | 下载 | 笔记无水印图片/视频 |
| [xiaohongshu-mcp](https://github.com/xpzouying/xiaohongshu-mcp) | 发布/搜索 | MCP 形式操作小红书（含发布笔记） |

## YouTube / 油管

| 工具 | 用途 | 说明 |
|---|---|---|
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | 下载 ✅ | 视频、字幕、播放列表、频道 |
| [youtubeuploader](https://github.com/porjo/youtubeuploader) | 上传 | Go 写的 OAuth 上传工具 |
| [youtube-upload](https://github.com/tokland/youtube-upload) | 上传 | Python，较久未更新 |
| [ytmusicapi](https://github.com/sigma67/ytmusicapi) | YouTube Music | 播放列表、搜索 |

## X（Twitter）

| 工具 | 用途 | 说明 |
|---|---|---|
| [twurl](https://github.com/twitter/twurl) | API 调用 | OAuth 授权的 curl，发推/查数据 |
| [xurl](https://github.com/xdevplatform/xurl) | API 调用 | X 官方开发者平台的 CLI |
| [gallery-dl](https://github.com/mikf/gallery-dl) | 下载 | 图片/视频/时间线 |
| yt-dlp | 下载 | 视频 |

## Cookies 导入（很多工具通用）

```bash
# yt-dlp 直接读浏览器 cookies（本机 Chrome 实测可用）
yt-dlp --cookies-from-browser chrome --simulate "https://www.bilibili.com/video/BV..."

# 导出 cookies.txt（仅在本机使用，勿提交到仓库！）
yt-dlp --cookies-from-browser chrome --cookies cookies.txt --skip-download "URL"
```

> ⚠️ cookies 等于账号登录态，切勿提交到 git。

## cookies 导入工具（`tools/`）

从浏览器 DevTools 复制的 cookie 字符串 → `cookies.txt` 或独立 Chrome 用户目录：

```bash
# cookie 走 stdin，不进 shell 历史
printf '%s' 'SESSDATA=...;bili_jct=...;DedeUserID=...' \
  | node tools/cookie-import.mjs --domain .bilibili.com --to txt --out cookies.txt

# 或写进一个独立 Chrome profile（给 puppeteer-core 自动化用）
printf '%s' 'SESSDATA=...;bili_jct=...' \
  | node tools/cookie-import.mjs --domain .bilibili.com --to profile --profile ~/.buildtmp/bili-profile
```

- 支持含 JSON 的值（如 `bmg_af_sc={"none":{...}}`）里的分号。
- `--to txt` 输出权限 0600 的 Netscape 格式，yt-dlp / curl / gallery-dl 直接可用。
- `--to profile` 需要 `puppeteer-core`（`npm i -g puppeteer-core` 并在本目录 `npm link puppeteer-core`）。
- 已实测：B站 cookies 导入后 `yt-dlp --cookies cookies.txt --list-subs` 能看到登录后才有的 `ai-zh` 字幕。

## 本机实测结果（2026-12-18，Linux，Chrome cookies）

| 平台 | 工具 | 命令 | 结果 |
|---|---|---|---|
| B站 | yt-dlp | `yt-dlp --cookies-from-browser chrome URL` | ✅ 元数据 + 实际下载成功（`tests/sample-BV1GJ411x7h7.m4a`） |
| YouTube | yt-dlp | 同上 / 不加 cookies | ❌ 无 cookies 时「Sign in to confirm you're not a bot」；带 cookies 时 n-challenge 求解失败（需 yt-dlp-ejs + JS runtime，本机装后仍失败） |
| 抖音 | yt-dlp | `--cookies-from-browser chrome` | ❌ HTTP 403，需要更新鲜的 cookies（`__ac_nonce` 等） |
| 快手 | yt-dlp | — | ❌ 本版 yt-dlp 无快手 extractor，URL 落入 generic |
| 小红书 | redbook CLI | `redbook search "claude code" --json` | ✅ 搜索成功（登录账号 Lilyco42）；阅读需带 `xsec_token` 的新鲜 URL |
| 小红书 | yt-dlp | `--cookies-from-browser chrome NOTE_URL` | ⚠️ 只能解析视频笔记，图文笔记报「No video formats」 |
| X | gallery-dl | `gallery-dl --cookies-from-browser chrome https://x.com/NASA` | ✅ 时间线图片列出成功；单条推文视频需实际视频推文 |
| X | twitter CLI | `twitter whoami` | ❌ 无法解密 Chrome cookies（系统 keyring 未解锁） |

> 备注：抖音/快手需要更新鲜的 cookies 或专用工具（TikTokDownloader / KS-Downloader）才能稳定下载；YouTube 的 n-challenge 在此环境未解决。
> 写操作实测（小红书，登录账号 Lilyco42）：点赞 ✅ / 取消点赞 ✅ / 回复评论 ✅ / 渲染图文卡片 ✅（需 `CHROME_PATH`）/ 发布笔记 ✅（API 方式会触发验证码 type=124；改用浏览器在创作服务平台发布成功，审核中）。

## 如何贡献

按平台分类补条目：`平台 | 工具名 | 链接 | 一句话说明 | 状态`。

## 介绍视频

`awesome-cli-video` 工程（Remotion，16:9 + 9:16）制作了一版 CLI 工具合集介绍片。
16:9 版已投稿 B站：https://space.bilibili.com/450979843 · YouTube：https://youtu.be/ZDHig9ok3XA（稿件名「awesome-cli：B站/抖音/快手/小红书/YouTube/X 的 CLI 工具合集」）。
