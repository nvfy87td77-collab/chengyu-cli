#!/usr/bin/env python3
"""
chengyu-cli: 简单的中文成语查询与学习工具
"""
import argparse
import json
import random
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "chengyu.json")

def load_data():
    if not os.path.exists(DATA_FILE):
        print("数据文件未找到，请检查 data/chengyu.json")
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def random_chengyu():
    data = load_data()
    if not data:
        return
    item = random.choice(data)
    print(f"📚 成语：{item['chengyu']}")
    print(f"🎵 拼音：{item['pinyin']}")
    print(f"💡 解释：{item['explanation']}")
    print(f"📝 例句：{item['example']}")
    print(f"📜 出处：{item.get('origin', 'N/A')}")

def search_chengyu(keyword):
    data = load_data()
    results = [item for item in data if keyword in item['chengyu'] or keyword in item['explanation']]
    if not results:
        print(f"未找到包含「{keyword}」的成语")
        return
    print(f"找到 {len(results)} 个结果：")
    for item in results:
        print(f"- {item['chengyu']} ({item['pinyin']}) : {item['explanation']}")

def list_all():
    data = load_data()
    print(f"共 {len(data)} 个成语：")
    for item in data:
        print(f"- {item['chengyu']}")

def main():
    parser = argparse.ArgumentParser(description="中文成语查询与学习CLI工具")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("random", help="随机显示一个成语")
    
    search_p = sub.add_parser("search", help="搜索成语")
    search_p.add_argument("keyword", help="关键词")

    sub.add_parser("list", help="列出所有成语")

    args = parser.parse_args()

    if args.command == "random":
        random_chengyu()
    elif args.command == "search":
        search_chengyu(args.keyword)
    elif args.command == "list":
        list_all()

if __name__ == "__main__":
    main()
