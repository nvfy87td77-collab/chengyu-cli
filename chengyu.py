#!/usr/bin/env python3
"""
chengyu-cli: 简单的中文成语查询与学习命令行工具
"""
import argparse
import json
import random
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "chengyu.json")

def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def random_chengyu():
    data = load_data()
    item = random.choice(data)
    print(f"\n【{item['word']}】 ({item['pinyin']})")
    print(f"释义：{item['meaning']}")
    print(f"例句：{item['example']}\n")

def search_chengyu(keyword):
    data = load_data()
    results = [item for item in data if keyword in item['word'] or keyword in item['meaning']]
    if not results:
        print(f"未找到与 '{keyword}' 相关的成语")
        return
    for item in results:
        print(f"\n【{item['word']}】 ({item['pinyin']})")
        print(f"释义：{item['meaning']}")
        print(f"例句：{item['example']}")
    print()

def main():
    parser = argparse.ArgumentParser(description="中文成语查询与学习CLI工具")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("random", help="随机显示一个成语")

    search_parser = subparsers.add_parser("search", help="搜索成语")
    search_parser.add_argument("keyword", help="搜索关键词")

    args = parser.parse_args()

    if args.command == "random":
        random_chengyu()
    elif args.command == "search":
        search_chengyu(args.keyword)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
