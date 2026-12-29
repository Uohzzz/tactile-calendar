<p align="center">
  <img src="www/icon-192.png" width="120" alt="Kairos 图标">
</p>

<h1 align="center">Kairos</h1>

<p align="center">拟态陶瓷风周 / 月日历 — 轻量、离线可用，支持 PWA 在线使用与 Android APK 下载。</p>

<p align="center">
  <a href="https://uohzzz.github.io/tactile-calendar/"><img alt="在线体验" src="https://img.shields.io/badge/PWA-在线体验-e86b4c?style=flat-square"></a>
  <a href="https://github.com/Uohzzz/tactile-calendar/releases/latest"><img alt="下载 APK" src="https://img.shields.io/badge/Android-下载%20APK-232930?style=flat-square"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-8f9ba7?style=flat-square"></a>
</p>

## 在线使用（PWA）

**👉 https://uohzzz.github.io/tactile-calendar/**

无需安装，用手机或电脑浏览器打开即可使用；支持离线访问与「添加到主屏幕」。

## 下载 Android APK

**👉 [前往 Releases 下载 `tactile-calendar.apk`](https://github.com/Uohzzz/tactile-calendar/releases/latest)**

- 由 GitHub Actions 自动构建（Capacitor + Android Gradle，`assembleDebug`）。
- 使用 debug 签名，首次安装时系统可能提示「未知来源 / 安装未知应用」，请允许浏览器或文件管理器安装即可。
- 支持 Android 5.1（API 22）及以上。

## 功能亮点

- **周 / 月两种视图**：顶部胶囊一键切换，可左右滑动或点箭头翻页。
- **拟态陶瓷质感**：柔和的新拟态阴影与凹槽，浅色陶瓷 + 深色暗瓷双主题，跟随系统或手动切换。
- **日程管理**：点击日期查看当天安排，右下角 `+` 新建日程，支持全天日程、时间与地点备注，可逐条删除。
- **每日重复项**：可在设置中按需显示或隐藏日常重复安排。
- **数据本地保存**：所有日程保存在浏览器 / App 的 `localStorage` 中，不联网、不上传，打开即用。
- **离线可用**：PWA 版通过 Service Worker 缓存应用外壳，断网也能打开。
- **动态日期图标**：浏览器标签页图标（favicon）会自动显示今天的日期（跨午夜自动更新）；Android APK 的桌面图标使用 31 个陶瓷日历日期图标，随当天日期自动切换并只显示一个图标。
- **触感与音效**：拟态陶瓷交互音效，以及可单独开关的震动反馈（Android APK 已声明 `VIBRATE` 权限）。

## 安装为手机应用

### Android（PWA）

1. 用 Chrome / Edge 打开 <https://uohzzz.github.io/tactile-calendar/>。
2. 点右上角菜单 → **「添加到主屏幕」/「安装应用」**。
3. 之后可从桌面图标全屏打开。

### iOS（PWA）

1. 用 Safari 打开 <https://uohzzz.github.io/tactile-calendar/>。
2. 点底部 **分享** 按钮 → **「添加到主屏幕」**。
3. 从主屏幕图标打开即可全屏使用。

### Android（APK）

1. 在手机上下载 [`tactile-calendar.apk`](https://github.com/Uohzzz/tactile-calendar/releases/latest)。
2. 点击安装，按提示允许「安装未知应用」。
3. 安装完成后从桌面打开「Kairos」。
4. 桌面图标上的日期数字会在当天首次打开并退出 App 后、系统日期/时区变化或重启手机时自动对应当天（首次安装当天默认显示构建当天的日期）。部分 Android 桌面在切换图标时可能短暂刷新桌面图标，这属于正常现象。

## 本地开发与构建

```bash
# 生成图标（可选，需要 Python + Pillow）
python3 scripts/make_icons.py

# 本地预览 PWA
python3 -m http.server 8080 --directory www

# 构建 Android APK（需要 Node 20、Java 17、Android SDK 34）
npm install
npx cap add android
python3 scripts/apply_android_icons.py android
npx cap sync android
cd android && ./gradlew assembleDebug
# 产物：android/app/build/outputs/apk/debug/app-debug.apk
```

## 目录结构

```
.
├── www/                       # PWA 站点（GitHub Pages 部署目录）
│   ├── index.html             # 日历本体（单文件，无外部依赖）
│   ├── manifest.json          # PWA 清单
│   ├── sw.js                  # Service Worker 离线缓存
│   ├── icon.svg / icon-192.png / icon-512.png / apple-touch-icon.png
├── assets/                    # 1024px 图标、自适应前景、启动图
├── scripts/
│   ├── make_icons.py          # 生成陶瓷风图标（Pillow）
│   └── apply_android_icons.py # 写入 Android 图标、31 天动态图标、启动图、清单权限/别名与 Java 辅助类
├── capacitor.config.json      # Capacitor 配置（appId: io.github.uohzzz.tactilecalendar）
├── package.json
└── .github/workflows/
    ├── pages.yml              # 推送 main 时自动部署到 GitHub Pages
    └── android-apk.yml        # 推送 main 时自动构建 APK 并发布到 Release v1.0.0
```

## 隐私

本项目不包含任何个人数据，也没有后端服务：日历内容与偏好设置仅保存在使用者本机的浏览器 / 应用内，不会上传到任何服务器。

## License

[MIT](LICENSE) © 2026 Uohzzz
