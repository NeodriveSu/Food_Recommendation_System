"""
自动从 .env 生成 .env.example
将敏感信息替换为占位符
"""

import re
from pathlib import Path

# 敏感字段的映射规则
SENSITIVE_PATTERNS = {
    # 密码类
    r'PASSWORD=.+': 'PASSWORD=YOUR_PASSWORD_HERE',
    r'SECRET_KEY=.+': 'SECRET_KEY=YOUR_SECRET_KEY_MINIMUM_32_CHARACTERS',

    # API Key类
    r'OPENAI_API_KEY=sk-.+': 'OPENAI_API_KEY=sk-YOUR_OPENAI_API_KEY_HERE',
    r'BAIDU_API_KEY=.+': 'BAIDU_API_KEY=YOUR_BAIDU_API_KEY_HERE',
    r'BAIDU_SECRET_KEY=.+': 'BAIDU_SECRET_KEY=YOUR_BAIDU_SECRET_KEY_HERE',

    # 数据库URL
    r'DATABASE_URL=mysql\+pymysql://([^:]+):([^@]+)@':
        r'DATABASE_URL=mysql+pymysql://\1:YOUR_PASSWORD@',
}


def generate_env_example():
    """生成 .env.example 文件"""

    # 读取 .env 文件
    env_file = Path('.env')
    if not env_file.exists():
        print("❌ 错误: .env 文件不存在！")
        return

    content = env_file.read_text(encoding='utf-8')

    # 应用替换规则
    example_content = content
    for pattern, replacement in SENSITIVE_PATTERNS.items():
        example_content = re.sub(pattern, replacement, example_content)

    # 添加文件头部说明
    header = """# ==================== 环境配置示例文件 ====================
# 这是配置文件的模板，请复制为 .env 并填入真实值
# 使用方法:
#   1. 复制此文件: cp .env.example .env
#   2. 编辑 .env 文件，填入真实的配置值
#   3. .env 文件不会被提交到 Git（已在 .gitignore 中）
#
# 如何生成 SECRET_KEY:
#   python -c "import secrets; print(secrets.token_urlsafe(32))"
#
# 注意: 所有标记为 YOUR_XXX_HERE 的值都需要替换！
# =============================================================

"""

    example_content = header + example_content

    # 写入 .env.example
    example_file = Path('.env.example')
    example_file.write_text(example_content, encoding='utf-8')

    print("✅ 成功生成 .env.example 文件！")
    print(f"📄 位置: {example_file.absolute()}")
    print("\n⚠️  请检查文件，确保没有泄露敏感信息！")


if __name__ == '__main__':
    generate_env_example()