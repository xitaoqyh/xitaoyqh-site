# Vercel 静态站点（含 Facebook OG 分享卡片）

一个零依赖的静态网站模板，Open Graph / Twitter 卡片、canonical、JSON-LD 和封面图都已配置好，部署后即可在 Facebook 分享出带标题、描述和图片的预览卡片。

## 目录结构

```
vercel-site/
├── index.html              页面与所有 SEO / OG 标签
├── styles.css              样式
├── vercel.json             Vercel 配置（安全头、静态资源缓存）
├── generate_og_image.py    重新生成分享封面图的脚本
└── assets/
    ├── og-image.png        1200×630 Facebook 分享封面
    └── favicon.svg         站点图标
```

## 部署到 Vercel

### 方式一：Git 导入（推荐）

1. 把本目录推送到你的 GitHub / GitLab / Bitbucket 仓库。
2. 登录 [vercel.com](https://vercel.com)，点 **Add New → Project**，导入该仓库。
3. Framework Preset 选 **Other**，Build Command 和 Output Directory 留空，直接点 **Deploy**。
4. 部署完成后得到 `https://xxx.vercel.app` 的地址，再到 **Settings → Domains** 添加正式域名 `www.xitaoqyh.com` 并配置 DNS。

### 方式二：Vercel CLI

```bash
npm i -g vercel
cd vercel-site
vercel --prod
```

首次运行会要求登录你的 Vercel 账号。

## 上线前必改的占位内容

在 `index.html` 中全局替换以下内容（同时改 `generate_og_image.py` 里的 `TITLE` / `SUBTITLE` / `FOOTER` 后重新生成封面图）：

| 占位符 | 替换成 |
| --- | --- |
| `你的网站名称` | 你的真实品牌 / 站点名 |
| `一句话价值主张` | 一句能说清网站价值的话 |
| ~~`your-site.vercel.app`~~ | **已填好**：正式域名 `www.xitaoqyh.com`（无需再改） |
| ~~`hello@example.com`~~ | **已填好**：`xitaoqyh@gmail.com`（无需再改） |
| `关键词1, 关键词2...` | 真实的目标关键词 |
| 正文中的段落 | 你自己的实际内容 |

**注意**：`og:image` 和 `og:url` 必须是完整的 `https://` 绝对地址，不能用相对路径，否则 Facebook 抓不到图片。

## 绑定自定义域名

Vercel 项目 → **Settings → Domains** → 添加 `www.xitaoqyh.com`，按提示在域名服务商处配置 DNS 记录（通常是 CNAME 指向 `cname.vercel-dns.com`，或 A 记录指向 `76.76.21.21`，以 Vercel 页面提示为准）。

`index.html` 中的 `og:url`、`og:image`、`canonical`、JSON-LD 以及封面图底部文字已经填好该域名，无需再改；绑定生效后直接验证即可。

## 在 Facebook 验证分享卡片

1. 打开 [Facebook Sharing Debugger](https://developers.facebook.com/tools/debug/)。
2. 粘贴你的线上网址，点 **Debug**。
3. 如果之前分享过该链接，点 **Scrape Again** 刷新缓存。
4. 检查 **Open Graph Metadata** 区域：标题、描述、图片是否都正确显示。
5. 若图片不显示，检查 `og:image` 是否为可公开访问的绝对 HTTPS 地址，且图片尺寸为 1200×630。
