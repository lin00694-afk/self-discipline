# 自律管理工具

帮助养成良好习惯、备考雅思的自我管理工具。

## 功能

| 功能 | 说明 |
|------|------|
| 每日打卡 | 早睡早起、运动、雅思学习 |
| 进度统计 | 连续天数、完成率、日历视图 |
| 日记 | 记录每日感悟和反思 |
| 学习计划 | 雅思4阶段学习计划 |
| 微信提醒 | 通过 Server酱 自动提醒 |

## 使用方法

### 1. 网页版（主界面）

双击打开 `index.html`，或在终端运行：

```bash
open ~/self_discipline_tool/index.html
```

功能：
- 每日打卡：点击完成习惯
- 进度统计：查看连续天数、完成率
- 日记：记录每日心得
- 学习计划：查看雅思备考计划

### 2. 微信提醒（需配置）

#### 配置 Server酱

1. 访问 https://sct.ftqq.com/ 注册账号
2. 获取 SendKey
3. 配置：

```bash
cd ~/self_discipline_tool
python3 remind.py config YOUR_SENDKEY
```

#### 测试发送

```bash
python3 remind.py test
```

#### 手动发送提醒

```bash
python3 remind.py morning   # 早间提醒
python3 remind.py afternoon # 下午学习提醒
python3 remind.py evening   # 晚间总结提醒
python3 remind.py sleep     # 睡前提醒
```

### 3. 自动提醒（macOS）

创建 crontab 定时任务：

```bash
crontab -e
```

添加以下内容：

```
# 早间提醒 7:00
0 7 * * * python3 ~/self_discipline_tool/remind.py morning

# 下午学习提醒 14:00
0 14 * * * python3 ~/self_discipline_tool/remind.py afternoon

# 晚间总结提醒 20:00
0 20 * * * python3 ~/self_discipline_tool/remind.py evening

# 睡前提醒 23:00
0 23 * * * python3 ~/self_discipline_tool/remind.py sleep
```

## 雅思学习计划

| 阶段 | 时间 | 重点 |
|------|------|------|
| 基础夯实 | 6/24 - 7/24 | 词汇、语法、精听精读 |
| 技能提升 | 7/25 - 8/25 | 剑桥真题、写作口语 |
| 冲刺模拟 | 8/26 - 9/24 | 全真模拟、错题复盘 |
| 考前冲刺 | 9/25 - 11/15 | 保持手感、心态调整 |

**考试日期：2026年11月15日**

## 数据存储

所有数据保存在浏览器 localStorage 中，不会上传服务器。

## 习惯目标

1. **早睡早起** - 23:00前上床，不带手机
2. **每日运动** - 至少30分钟
3. **雅思学习** - 听说读写每日练习

---

💪 坚持就是胜利！
