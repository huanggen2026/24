#!/usr/bin/env python3
"""
算24点游戏
随机生成4个1-10的数字，通过加减乘除运算得到24
"""

import random
import itertools
from fractions import Fraction


def generate_numbers():
    """随机生成4个1-10的数字"""
    return [random.randint(1, 10) for _ in range(4)]


def evaluate_expression(nums, ops):
    """
    尝试所有可能的运算顺序和组合
    nums: 4个数字
    ops: 3个运算符
    返回是否能算出24，以及对应的表达式
    """
    # 尝试所有数字排列
    for perm in itertools.permutations(nums):
        a, b, c, d = perm
        # 尝试所有运算符组合
        for op1, op2, op3 in itertools.product(ops, repeat=3):
            # 尝试不同的运算顺序 (使用括号)
            expressions = [
                # ((a op b) op c) op d
                f"(({a} {op1} {b}) {op2} {c}) {op3} {d}",
                # (a op (b op c)) op d
                f"({a} {op1} ({b} {op2} {c})) {op3} {d}",
                # (a op b) op (c op d)
                f"({a} {op1} {b}) {op2} ({c} {op3} {d})",
                # a op ((b op c) op d)
                f"{a} {op1} (({b} {op2} {c}) {op3} {d})",
                # a op (b op (c op d))
                f"{a} {op1} ({b} {op2} ({c} {op3} {d}))",
            ]
            
            for expr in expressions:
                try:
                    # 使用Fraction避免浮点数精度问题
                    result = eval(expr.replace('/', '//'))
                    if isinstance(result, int) and result == 24:
                        return True, expr
                    # 也检查浮点数结果
                    result_float = eval(expr)
                    if abs(result_float - 24) < 1e-9:
                        return True, expr
                except:
                    continue
    
    return False, None


def has_solution(nums):
    """检查给定的4个数字是否有解"""
    ops = ['+', '-', '*', '/']
    has_sol, _ = evaluate_expression(nums, ops)
    return has_sol


def find_solution(nums):
    """找出给定数字的解法"""
    ops = ['+', '-', '*', '/']
    has_sol, expr = evaluate_expression(nums, ops)
    if has_sol:
        return expr
    return None


def get_user_input():
    """获取用户输入的表达式"""
    while True:
        expr = input("请输入你的算式 (或输入 'q' 退出, 'n' 换新题, 'h' 提示): ").strip()
        if expr.lower() in ['q', 'quit', 'exit']:
            return 'quit'
        if expr.lower() in ['n', 'new']:
            return 'new'
        if expr.lower() in ['h', 'hint', '提示']:
            return 'hint'
        return expr


def validate_expression(expr, nums):
    """
    验证用户输入的表达式
    检查是否使用了给定的数字，且每个数字恰好使用一次
    """
    # 提取表达式中的数字
    import re
    used_nums = re.findall(r'\d+', expr)
    used_nums = [int(n) for n in used_nums]
    
    # 检查是否使用了正确的数字
    if sorted(used_nums) != sorted(nums):
        return False, f"必须使用给定的数字: {nums}，每个数字恰好一次"
    
    # 检查表达式是否合法
    try:
        result = eval(expr)
        return True, result
    except Exception as e:
        return False, f"表达式错误: {e}"


def play_game():
    """主游戏循环"""
    print("=" * 50)
    print("       🎮 算24点游戏 🎮")
    print("=" * 50)
    print("规则：用4个数字，通过加减乘除算出24")
    print("每个数字必须且只能使用一次")
    print("命令：q-退出, n-换新题, h-提示")
    print("=" * 50)
    
    while True:
        # 生成有解的题目
        while True:
            nums = generate_numbers()
            if has_solution(nums):
                break
        
        print(f"\n📋 新题目: {nums[0]}, {nums[1]}, {nums[2]}, {nums[3]}")
        print("-" * 30)
        
        while True:
            user_input = get_user_input()
            
            if user_input == 'quit':
                print("👋 再见！")
                return
            
            if user_input == 'new':
                print("\n🔄 换新题目...")
                break
            
            if user_input == 'hint':
                solution = find_solution(nums)
                if solution:
                    print(f"💡 提示: {solution}")
                else:
                    print("❌ 这题无解（理论上不应该发生）")
                continue
            
            # 验证用户答案
            is_valid, result = validate_expression(user_input, nums)
            
            if not is_valid:
                print(f"❌ {result}")
                continue
            
            if abs(float(result) - 24) < 1e-9:
                print(f"✅ 正确！{user_input} = {result}")
                print("🎉 恭喜你算出来了！")
                print("-" * 30)
                break
            else:
                print(f"❌ 结果是 {result}，不是24，再试试！")


def solve_mode():
    """解题模式：输入4个数字，程序给出解法"""
    print("=" * 50)
    print("       🔍 24点求解器")
    print("=" * 50)
    print("输入4个数字（空格分隔），我会帮你找出解法")
    print("输入 'q' 返回主菜单")
    print("=" * 50)
    
    while True:
        user_input = input("\n请输入4个数字: ").strip()
        
        if user_input.lower() in ['q', 'quit', 'exit']:
            return
        
        try:
            nums = list(map(int, user_input.split()))
            if len(nums) != 4:
                print("❌ 请输入恰好4个数字")
                continue
            
            if not all(1 <= n <= 10 for n in nums):
                print("❌ 数字必须在1-10之间")
                continue
            
            print(f"\n🔍 正在求解: {nums}...")
            solution = find_solution(nums)
            
            if solution:
                print(f"✅ 找到解法: {solution}")
                # 验证结果
                result = eval(solution)
                print(f"   验证: {solution} = {result}")
            else:
                print("❌ 这4个数字无解")
                
        except ValueError:
            print("❌ 请输入有效的数字")


def main():
    """主菜单"""
    while True:
        print("\n" + "=" * 50)
        print("       🎯 算24点")
        print("=" * 50)
        print("1. 开始游戏")
        print("2. 求解模式（输入数字找解法）")
        print("3. 退出")
        print("=" * 50)
        
        choice = input("请选择 (1/2/3): ").strip()
        
        if choice == '1':
            play_game()
        elif choice == '2':
            solve_mode()
        elif choice == '3':
            print("👋 再见！")
            break
        else:
            print("❌ 无效选择，请重新输入")


if __name__ == "__main__":
    main()
