#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自律提醒工具 - 通过 Server酱 推送微信提醒
每日提醒：早睡、运动、雅思学习
"""

import json
import requests
from datetime import datetime, time
from pathlib import Path

# 配置文件路径
CONFIG_FILE = Path(__file__).parent / "config.json"

def load_config():
    """加载配置"""
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_config(config):
    """保存配置"""
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)

def send_message(title, content, sendkey):
    """通过 Server酱 发送消息"""
    url = f"https://sctapi.ftqq.com/{sendkey}.send"
    data = {
        "title": title,
        "desp": content
    }
    try:
        resp = requests.post(url, data=data, timeout=10)
        result = resp.json()
        if result.get("code") == 0:
            print(f"✓ 消息发送成功: {title}")
            return True
        else:
            print(f"✗ 发送失败: {result.get('message', '未知错误')}")
            return False
    except Exception as e:
        print(f"✗ 发送异常: {e}")
        return False

def get_reminder_content(reminder_type):
    """获取提醒内容"""
    now = datetime.now()
    date_str = now.strftime("%Y年%m月%d日")

    if reminder_type == "morning":
        return {
            "title": "🌅 早起打卡提醒",
            "content": f"""
**{date_str} 早安！**

新的一天开始了，记得完成今日目标：

✅ **每日运动** - 至少30分钟
✅ **雅思学习** - 听说读写练起来

💪 坚持就是胜利！
"""
        }
    elif reminder_type == "afternoon":
        return {
            "title": "📚 学习提醒",
            "content": f"""
**{date_str} 下午好！**

现在是学习的好时机：

📖 **雅思学习时间**
- 听力：精听练习 1小时
- 阅读：精读练习 1小时
- 写作：完成1篇作文
- 口语：练习30分钟

🎯 距离考试还有 {(datetime(2026, 11, 15) - now).days} 天
"""
        }
    elif reminder_type == "evening":
        return {
            "title": "🌙 晚间提醒",
            "content": f"""
**{date_str} 晚上好！**

今日任务完成情况如何？

📝 **睡前检查：**
- [ ] 运动完成了吗？
- [ ] 雅思学习完成了吗？
- [ ] 写日记了吗？

⏰ **重要提醒：**
- 23:00 前上床
- 不要带手机上床
- 保证充足睡眠

明天继续加油！💪
"""
        }
    elif reminder_type == "sleep":
        return {
            "title": "💤 该睡觉啦！",
            "content": f"""
**现在是 23:00**

🌙 该放下手机，准备睡觉了！

**记住：**
- ❌ 不要带手机上床
- ✅ 设置好明早闹钟
- ✅ 放松心情，安心入睡

早睡早起，明天更有精神！
"""
        }
    return None

def remind(reminder_type):
    """发送提醒"""
    config = load_config()
    sendkey = config.get("sendkey", "")

    if not sendkey:
        print("请先配置 Server酱 SendKey")
        print("运行: python remind.py config YOUR_SENDKEY")
        return False

    content = get_reminder_content(reminder_type)
    if not content:
        print(f"未知的提醒类型: {reminder_type}")
        return False

    return send_message(content["title"], content["content"], sendkey)

def setup_config(sendkey):
    """配置 SendKey"""
    config = load_config()
    config["sendkey"] = sendkey
    save_config(config)
    print(f"✓ SendKey 已保存到 {CONFIG_FILE}")

def main():
    import argparse

    parser = argparse.ArgumentParser(description="自律提醒工具")
    parser.add_argument("command", choices=["config", "morning", "afternoon", "evening", "sleep", "test"],
                        help="命令: config(配置), morning(早间), afternoon(下午), evening(晚间), sleep(睡前), test(测试)")
    parser.add_argument("sendkey", nargs="?", help="Server酱 SendKey (仅config命令需要)")

    args = parser.parse_args()

    if args.command == "config":
        if not args.sendkey:
            print("请提供 SendKey: python remind.py config YOUR_SENDKEY")
            return
        setup_config(args.sendkey)
    elif args.command == "test":
        config = load_config()
        sendkey = config.get("sendkey", "")
        if sendkey:
            send_message("🎯 测试消息", "这是一条测试消息，配置成功！", sendkey)
        else:
            print("请先配置 SendKey")
    else:
        remind(args.command)

if __name__ == "__main__":
    main()
