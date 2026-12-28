# 拾阅

**拾阅**是 [Legado（阅读）](https://github.com/gedoor/legado) 的精简衍生版，界面基于 [Legado with MD3](https://github.com/HapeLee/legado-with-MD3) 的 Material Design 3 重构。

只做一件事：**把复杂功能去掉，留下干净的阅读体验。**

## 下载

最新构建：<https://github.com/libaoxin123/shiyue/releases/latest>

APK 为 debug 签名，`applicationId` 是 `com.shiyue.reader.debug`，可与官方 Legado、Legado with MD3 同时安装。

## 定位

只保留阅读链路：书架、阅读、书源、搜索，外加漫画阅读。

- 底部 3 个 Tab：书架 / 发现 / 我的
- 阅读页全屏，文字与漫画两种模式
- 设置按「书架外观 / 阅读排版 / 书源与规则 / 备份缓存 / 其他」分组，只留真正会用到的开关
- 不做 RSS、AI 助手、书籍知识图谱、有声书多角色配音、视频播放，也不做漫画的 AI 翻译与 OCR

## 功能

- 本地 TXT、EPUB 阅读，智能扫描本地文件
- 书源规则（JS 规则、调试、导入导出、登录），`modules:rhino` 提供规则执行
- 阅读排版：字体、字号、行距、段距、背景、夜间、简繁转换、净化替换、TXT 目录规则
- 翻页模式：覆盖、仿真、滑动、滚动
- 漫画：双页、卷/话、跨页阅读、本地图片缓存
- WebDAV 备份与恢复
- 无广告、无账号、数据全部在本地

## 构建

需要 JDK 21、Python 3.11+、Android SDK（platform 37.x）。首次检出后：

```bash
git submodule update --init modules/miuix modules/coui modules/mochi
python scripts/prepare-ui-forks.py
./gradlew assembleAppCoreDebug
```

仓库自带的 GitHub Actions 也可以直接出包：`Actions → Bootstrap ShiYue → Run workflow`，成功后会自动发到 Releases。

## 与上游的差异

- `applicationId` 改为 `com.shiyue.reader`，应用名改为「拾阅」
- 只保留 `appCore` 变体（不含 ONNX Runtime 与本地 OCR 模型）
- 逐步裁剪非阅读功能，见提交历史

## 许可

本项目遵循 **GPL-3.0**，与上游一致。分发修改版时必须同时公开源码并保留本许可与上游署名。

## 致谢

- [gedoor/legado](https://github.com/gedoor/legado)：阅读的原始实现
- [HapeLee/legado-with-MD3](https://github.com/HapeLee/legado-with-MD3)：Material Design 3 重构与本仓库的直接基础
- [ItosEO/COUI-Kit](https://github.com/ItosEO/COUI-Kit)、[compose-miuix-ui/miuix](https://github.com/compose-miuix-ui/miuix)、[feice11/mochi-compose](https://github.com/feice11/mochi-compose)：UI 组件与动效
- [Kyant0/AndroidLiquidGlass](https://github.com/Kyant0/AndroidLiquidGlass)、[jordond/MaterialKolor](https://github.com/jordond/MaterialKolor) 等开源项目
