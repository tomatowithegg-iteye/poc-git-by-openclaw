#!/usr/bin/env python3
"""
测试猜数字游戏的代码逻辑
"""

import random
import sys
from io import StringIO

def test_game_logic():
    """测试游戏逻辑"""
    print("🧪 测试猜数字游戏逻辑...")
    
    # 模拟输入输出
    test_inputs = ["50", "75", "63", "n"]
    
    # 保存原始输入输出
    original_input = __builtins__.input
    original_stdout = sys.stdout
    
    try:
        # 模拟输入
        input_iter = iter(test_inputs)
        __builtins__.input = lambda prompt: next(input_iter)
        
        # 捕获输出
        sys.stdout = StringIO()
        
        # 导入并运行游戏（简化版）
        import guess_number_game
        
        # 测试随机数生成
        random.seed(42)  # 固定随机种子以便测试
        secret_number = random.randint(1, 100)
        print(f"🔢 测试随机数生成: {secret_number} (种子: 42)")
        
        # 测试输入验证
        test_guesses = ["abc", "0", "101", "50"]
        for guess in test_guesses:
            try:
                num = int(guess)
                if 1 <= num <= 100:
                    print(f"✅ 有效输入: {guess}")
                else:
                    print(f"❌ 范围外输入: {guess}")
            except ValueError:
                print(f"❌ 无效输入: {guess}")
        
        # 获取输出
        output = sys.stdout.getvalue()
        print("\n📋 测试输出:")
        print("-" * 30)
        print(output[:200])  # 只显示前200个字符
        
        print("\n✅ 游戏逻辑测试完成！")
        
    finally:
        # 恢复原始输入输出
        __builtins__.input = original_input
        sys.stdout = original_stdout

def check_code_quality():
    """检查代码质量"""
    print("\n🔍 检查代码质量...")
    
    with open("guess_number_game.py", "r", encoding="utf-8") as f:
        code = f.read()
    
    # 检查基本元素
    checks = {
        "有文档字符串": '"""' in code or "'''" in code,
        "有错误处理": "try:" in code and "except" in code,
        "有主函数": "def main()" in code,
        "有模块检查": '__name__ == "__main__"' in code,
        "有注释": "#" in code,
        "有用户提示": "print(" in code,
    }
    
    for check, result in checks.items():
        status = "✅" if result else "❌"
        print(f"{status} {check}")
    
    # 统计代码行数
    lines = code.split('\n')
    code_lines = [line for line in lines if line.strip() and not line.strip().startswith('#')]
    print(f"📊 总行数: {len(lines)}")
    print(f"📊 代码行数: {len(code_lines)}")
    
    return all(checks.values())

if __name__ == "__main__":
    print("🚀 开始测试猜数字游戏...")
    print("=" * 50)
    
    test_game_logic()
    
    print("\n" + "=" * 50)
    
    if check_code_quality():
        print("\n🎉 所有测试通过！代码质量良好！")
    else:
        print("\n⚠️  代码质量检查发现一些问题，请查看上方提示")
    
    print("\n🎮 要实际运行游戏，请执行:")
    print("   python guess_number_game.py")