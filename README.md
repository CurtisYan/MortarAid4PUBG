# Mortar Aid For PUBG

PUBG 迫击炮测距工具。通过地图比例尺测距，并按游戏内高低差修正结果。仅用于技术交流和娱乐。

[下载入口 1（蓝奏云，密码：1234）](https://curtisyan.lanzouu.com/b00wo9rdmj) · [下载入口 2（GitHub Releases）](https://github.com/CurtisYan/MortarAid4PUBG/releases/latest)

[测距原理与参考资料](docs/theory.md) · [打包与开发说明](docs/development.md) · [English](README.en.md)

## 快捷键

| 快捷键 | 功能 |
| --- | --- |
| `Alt + Q` | 开始或退出测距 |
| `Alt + 鼠标左键` | 标点 |
| `Alt + 鼠标右键` | 重新标点 |
| `Alt + R` | 在结果显示期间自动设置游戏内的迫击炮距离刻度 |

菜单栏的「设置」可切换语言、调整 Alt + Q 触发窗口（0.3、0.5 或 0.8 秒），以及设置 Alt + R 结果保留时长（5、8、10 或 15 秒，默认 5 秒）。结果显示和 Alt + R 的有效时间使用同一个设置，选定后自动保存。

快捷键无法触发时，可尝试右键程序图标，选择「以管理员身份运行」。

## 三步测距

1. 打开游戏地图，按 `Alt + Q`。标记地图上一段 100 米网格的两个端点，校准比例尺。完成下一步前保持地图缩放不变。

   ![地图比例尺标点](img/guide-step1.png)

2. 在地图上依次标记自己和目标的位置。
3. 在游戏中坐上迫击炮，按 `Tab` 或 `Esc` 显示鼠标指针，再标记屏幕上的目标图标。结果显示后，可按 `Alt + R` 自动调距。

   ![游戏中的目标图标标点](img/guide-step2.png)
