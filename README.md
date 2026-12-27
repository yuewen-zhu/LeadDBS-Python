# Lead-DBS · Python 首窗

个人学习用的非官方复现，以 [Lead-DBS 2014 快照](https://github.com/netstim/leaddbs/tree/5dd44470dd476efa30438d1e4fe6f6045ef61a66) 为功能参照。当前窗口源自早期 AI 辅助教学示例，经过整理并增加了回归测试。只演示桌面界面，不含病例、配准或临床决策功能。

窗口的客户区应为 900 × 620，白底，标题为 Welcome to LEAD-DBS，左上角灰字 Welcome to Lead-DBS。测试会将文字从 x=40 移到 80，在独立窗口中读回位置并关闭。

安装含 Tk 的 Python 3，在有桌面显示的环境中运行

~~~bash
python gui_demo_01.py
python -m unittest -v
~~~

`build_window()` 只创建控件，`gui_demo_01()` 再启动事件循环。测试直接读控件属性，不需要手动关闭窗口。
