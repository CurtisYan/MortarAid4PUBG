# 打包与开发

[返回使用说明](../README.md) · [English](development.en.md)

## Windows 打包

在仓库根目录安装 `requirements.txt` 中的依赖和 PyInstaller。默认发布为单文件 EXE。

```bash
python.exe -m PyInstaller --clean --noconfirm --onefile --windowed --uac-admin --name MortarAid --icon img\icon.ico --add-data "img;img" main.py
```

也可用 spec 生成 onedir 目录，再压缩发布。

```bash
python.exe -m PyInstaller --clean --noconfirm MortarAid.spec
```

```powershell
Compress-Archive -Path .\dist\MortarAid\* -DestinationPath .\dist\MortarAid-win64.zip -Force
```

## 开发者流程

### 0) 代码结构

- `main.py`：应用组装层，负责页面切换、流程编排与事件连接。
- `mortar_tools/calculator.py`：测距、仰角和最终射程计算。
- `mortar_tools/hotkey_state.py`：Alt/Q 热键状态机（启动判定、退出防误触）。
- `mortar_tools/settings_store.py`：设置文件读写与路径解析。
- `mortar_tools/i18n_texts.py`：中英文文案集中管理。

以下逻辑位于 `main.py`，用于避免误触并保证测量流程可控。

### 1) 启动流程（Alt + Q）

- 记录 Alt 和 Q 的按下时刻。
- 只有两键按下时间差 <= `start_combo_max_interval`（可配置）才触发启动。
- 支持 Alt 先按或 Q 先按。

### 2) 流程中退出（Alt + Q）

- 进入测量后的前 1.5 秒是防误触窗口（从触发开始 Alt + Q 起计时）。
- 在这 1.5 秒内：
	- 仅触发 1 次 Alt + Q：窗口结束后退出流程。
	- 触发多次 Alt + Q：判定为误触，不退出流程。
- 超过这 1.5 秒后，流程中 Alt + Q 会直接退出，不再走 1.5 秒判定。

### 3) 流程中重置（Alt + 右键）

- 流程中按住 Alt 并右键，会设置 `reset_requested = True`。
- 当前步骤会中断并回到第一步（设置100米比例尺：第一个点）。

### 4) 流程中标点（Alt + 左键）

- 按住 Alt 并左键，记录鼠标屏幕坐标。
- 按步骤采集比例尺点、测距点和仰角点。

### 5) 结果窗口内快速调距（Alt + R）

- 最终距离计算完成后，结果窗口显示 `result_hold_seconds` 秒（1–60 秒，默认 5 秒）。
- 结果显示期间按 `Alt + R`，会触发自动滚轮调距。
- 自动调距会先重置到 700，再滚动到计算结果对应刻度。

### 6) 设置页与设置持久化

- 主窗口是“首页/设置页/帮助页”单窗口切换。
- 设置页可修改语言、Alt + Q 触发窗口和 Alt + R 结果保留时长。
- Windows 下配置写入 `%APPDATA%/MortarAid/settings.json`。
- 若新路径不存在，会兜底读取旧版根目录 `settings.json`。
- `settings.json` 建议仅用于本机运行配置，不参与协作合并。
