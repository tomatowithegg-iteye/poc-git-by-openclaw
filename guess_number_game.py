#!/usr/bin/env python3
"""
猜数字小游戏
玩家需要猜出1-100之间的随机数字
"""

import random
import sys

def guess_number_game():
    """猜数字游戏主函数"""
    print("🎮 欢迎来到猜数字游戏！")
    print("=" * 40)
    print("游戏规则：")
    print("1. 我会随机生成一个1-100之间的数字")
    print("2. 你有10次机会猜出这个数字")
    print("3. 每次猜完后我会告诉你猜大了还是猜小了")
    print("4. 猜对即获胜，10次机会用完则失败")
    print("=" * 40)
    
    # 生成随机数字
    secret_number = random.randint(1, 100)
    max_attempts = 10
    attempts = 0
    
    print(f"\n🎯 我已经想好了一个1-100之间的数字，你有{max_attempts}次机会！")
    
    while attempts < max_attempts:
        attempts += 1
        remaining_attempts = max_attempts - attempts + 1
        
        try:
            # 获取玩家输入
            guess = input(f"\n📝 第{attempts}次尝试（还剩{remaining_attempts}次机会）: ")
            
            # 验证输入
            guess = int(guess)
            
            if guess < 1 or guess > 100:
                print("⚠️  请输入1-100之间的数字！")
                attempts -= 1  # 不消耗尝试次数
                continue
            
            # 判断猜测结果
            if guess < secret_number:
                print(f"📈 太小了！试试更大的数字。")
            elif guess > secret_number:
                print(f"📉 太大了！试试更小的数字。")
            else:
                print(f"🎉 恭喜你！猜对了！")
                print(f"✨ 你用了{attempts}次机会猜中了数字{secret_number}！")
                
                # 根据尝试次数给出评价
                if attempts <= 3:
                    print("🏆 太厉害了！你是猜数字大师！")
                elif attempts <= 6:
                    print("👍 不错哦！表现很好！")
                elif attempts <= 9:
                    print("😊 还好赶上了！继续加油！")
                else:
                    print("😅 好险！差点就输了！")
                
                return True  # 游戏胜利
        
        except ValueError:
            print("❌ 请输入有效的数字！")
            attempts -= 1  # 不消耗尝试次数
            continue
    
    # 机会用完，游戏失败
    print(f"\n💀 很遗憾，你没有猜中！")
    print(f"🔍 正确的数字是：{secret_number}")
    print("😢 下次加油吧！")
    return False  # 游戏失败

def show_statistics():
    """显示游戏统计信息"""
    print("\n📊 游戏统计：")
    print("-" * 30)
    print("🎮 游戏名称：猜数字小游戏")
    print("📅 版本：1.0.0")
    print("👨‍💻 作者：OpenClaw助手")
    print("📝 描述：经典的猜数字游戏，锻炼逻辑思维")
    print("-" * 30)

def main():
    """主程序"""
    play_again = True
    
    while play_again:
        # 运行游戏
        guess_number_game()
        
        # 询问是否再玩一次
        while True:
            choice = input("\n🔄 想再玩一次吗？(y/n): ").lower()
            if choice in ['y', 'yes', '是', '好']:
                print("\n" + "=" * 40)
                print("🎮 开始新游戏！")
                print("=" * 40)
                break
            elif choice in ['n', 'no', '否', '不']:
                play_again = False
                break
            else:
                print("❌ 请输入 y/n 或 是/否")
    
    # 显示统计信息
    show_statistics()
    print("\n👋 感谢游玩！再见！")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 游戏被中断，再见！")
        sys.exit(0)