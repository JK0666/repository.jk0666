# JK0666 Repository

[Install in Kodi · 安装指南](https://jk0666.github.io/repository.jk0666/) · [Repository ZIP](https://jk0666.github.io/repository.jk0666/repository.jk0666-1.0.0.zip) · [SHA-256](https://jk0666.github.io/repository.jk0666/repository.jk0666-1.0.0.zip.sha256)

Use this address in Kodi's file manager

```text
https://jk0666.github.io/repository.jk0666/
```

Select **Install from zip file**, choose the repository ZIP, then open **Install from repository → JK0666 Repository**. Only enable unknown sources for a repository you trust. Choose this repository as the install source and enable automatic updates in Kodi and for each add-on. Existing installations from another source may require manual selection under **Versions**. Reinstall the same version manually to change its source. Back up your settings before switching.

## Add-ons and release notes

Please report issues with your device model, system and add-on version. Kodi may automatically update add-ons from this repository. To review them first, disable automatic updates for those add-ons before refreshing.

- [Emby Video Helper](https://github.com/JK0666/Emby-NextGen-CE-LE) · [Download ZIP](https://jk0666.github.io/repository.jk0666/plugin.video.emby-next-gen/plugin.video.emby-next-gen-10.1.2.1.zip) · **10.1.2.1** · Install NextGen first, then the helper for dynamic libraries. ISO playback on cloud mounts needs device testing.
- [ELEC Boot Animation](https://github.com/JK0666/ELEC-Boot-Animation-Generator) · **[CE/LE ZIP](https://github.com/JK0666/ELEC-Boot-Animation-Generator/releases/download/v1.1.0/script.elec.bootanimation-1.1.0.zip)** · **[RK3588 ZIP](https://github.com/JK0666/ELEC-Boot-Animation-Generator/releases/download/rk-v1.1.0/script.elec.bootanimation.rk-1.1.0-RK3588-LE.zip)**
  - CE/LE 1.1.0 · Static splash and one playback on compatible CE devices. Reapply older CE animations after upgrading.
  - RK3588 / RK3588S 1.1.0 supports one-boot playback on LibreELEC R2011 only. Other models get diagnostics only. Remove the test service before uninstalling.

- [ELEC HDMI Relink](https://github.com/JK0666/ELEC-HDMI-Relink) · [Download ZIP](https://jk0666.github.io/repository.jk0666/service.elec.hdmirelink/service.elec.hdmirelink-1.0.2.zip) · **1.0.2 Beta** for Intel LibreELEC. Helps recover persistent black screens after HDMI handshakes. Only read-only checks have passed on NUC11 Hades. Run the compatibility check on your device. Actual recovery remains unverified.

- [Emby NextGen CE/LE](https://github.com/JK0666/Emby-NextGen-CE-LE) · [Download ZIP](https://jk0666.github.io/repository.jk0666/plugin.service.emby-next-gen/plugin.service.emby-next-gen-12.5.5.5.zip) · **12.5.5.5 release**. Unofficial patch of quickmic’s [12.5.5 beta](https://github.com/MediaBrowser/plugin.video.emby). Background library cover refresh, transparent logo fallback and episode source selection on LibreELEC. CoreELEC validation pending. Shares the upstream add-on ID. Review your preferred update source before switching.
- [Roon Remote for Kodi](https://github.com/JK0666/Roon-Remote-for-Kodi) · [Download ZIP](https://jk0666.github.io/repository.jk0666/plugin.audio.roon/plugin.audio.roon-0.2.2.zip) · **0.2.2**. LibreELEC with Python 3.10+ and Roon Server. Improved 4K interface and playlists. The public build replaces private defaults with local settings. Enter the server LAN IPv4 address and approve the extension in Roon. For optional Harmony volume control, set the hub address, device ID and exact zone name or ID. Use a unique zone. Restart Kodi after changing servers.
- [ELEC HUD Remote](https://github.com/JK0666/ELEC-HUD-Remote) · [Download ZIP](https://jk0666.github.io/repository.jk0666/service.le.monitor/service.le.monitor-1.4.3.2.zip) · **1.4.3.2 release**. Listed as **ELEC Hud Monitor**. Open the Kodi device address on port 8766 from a trusted LAN. Do not expose this port to the internet. Includes Harmony controls and revised hardware meters. Bundled spectrum support targets CoreELEC 21 ARMv7 and LibreELEC 22 x86-64 only.

## 简体中文

如遇问题，请反馈设备型号、系统和插件版本。Kodi 可能自动更新同一来源的插件。如需先审核，请在刷新前关闭对应插件的自动更新。

- [Emby Video Helper](https://github.com/JK0666/Emby-NextGen-CE-LE) · [Download ZIP](https://jk0666.github.io/repository.jk0666/plugin.video.emby-next-gen/plugin.video.emby-next-gen-10.1.2.1.zip) · **10.1.2.1**。先装 NextGen，再按提示安装本库的动态分库助手。云端挂载 ISO 实播待验证。
- [ELEC Boot Animation](https://github.com/JK0666/ELEC-Boot-Animation-Generator) · **[CE/LE ZIP](https://github.com/JK0666/ELEC-Boot-Animation-Generator/releases/download/v1.1.0/script.elec.bootanimation-1.1.0.zip)** · **[RK3588 ZIP](https://github.com/JK0666/ELEC-Boot-Animation-Generator/releases/download/rk-v1.1.0/script.elec.bootanimation.rk-1.1.0-RK3588-LE.zip)**
  - CE/LE 1.1.0 · CE 静态过场后单次播放，旧版动画升级后需重新应用。
  - RK3588 / RK3588S 1.1.0 仅限 LibreELEC R2011 单次试播，其他机型仅检测。卸载前请先取消并移除试播服务。

[ELEC HDMI Relink 1.0.2 测试版](https://jk0666.github.io/repository.jk0666/service.elec.hdmirelink/service.elec.hdmirelink-1.0.2.zip) 适用于 Intel LibreELEC，尝试改善 HDMI 重新握手后持续黑屏问题。NUC11 Hades 仅通过只读接口检测，实际恢复效果待验证。请在停止播放后运行插件，选择「兼容性檢查」。

在 Kodi 文件管理器中添加上述地址。仅在信任此软件源时启用未知来源。选择「从 ZIP 文件安装」，安装软件源后进入「从库安装 → JK0666 Repository」。选择本库作为安装来源，并开启 Kodi 及各插件的自动更新。已从其他来源安装的插件可能需要在「版本」中手动选择本库。同版本切换来源需手动重装，请先备份设置。

- [Emby NextGen CE/LE 12.5.5.5 正式版](https://jk0666.github.io/repository.jk0666/plugin.service.emby-next-gen/plugin.service.emby-next-gen-12.5.5.5.zip)。基于官方 12.5.5 Beta，改进后台分库封面同步、透明标志回退及 LibreELEC 剧集选源。CoreELEC 尚待验收。与上游共用插件 ID，请注意更新来源。
- [Roon Remote for Kodi 0.2.2](https://jk0666.github.io/repository.jk0666/plugin.audio.roon/plugin.audio.roon-0.2.2.zip)。适用于 LibreELEC，需 Python 3.10 或更高版本及 Roon Server。优化 4K 界面及播放列表。公开版已移除私人默认设置。请填写服务器局域网 IPv4 地址并在 Roon 中授权。使用 Harmony 音量控制时，请设置 Hub 地址、设备编号及唯一的播放区域名称或编号。更换服务器后请重启 Kodi。
- [ELEC HUD Remote 1.4.3.2 正式版](https://jk0666.github.io/repository.jk0666/service.le.monitor/service.le.monitor-1.4.3.2.zip)。在 Kodi 中显示为 ELEC Hud Monitor。请在可信局域网内通过浏览器访问 Kodi 设备的 8766 端口，切勿将端口开放至互联网。新增 Harmony 音量控制并优化硬件仪表。内置频谱适用于 CoreELEC 21 ARMv7 及 LibreELEC 22 x86-64。

## Publishing

Replace the old ZIP in `packages/` with a reviewed package named `<addon-id>-<version>.zip`. Increment the version in its manifest. Keep one package per ID. Run `python3 build.py` in a clean checkout. A push to main rebuilds the index, SHA-256 files, artwork and installer, then publishes to GitHub Pages. A failed build leaves the previous site in place. Kodi checks the index periodically. Updates require a newer compatible version.

Maintained by JK0666. Independent distribution. Original authors and licence notices are retained inside the packages. The Emby ZIP includes its Python source, GPL v2 licence and changelog. Roon and HUD include third-party notices. No additional licence is granted for third-party artwork or trademarks.
