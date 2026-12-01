def get_assert(output, context):
    """
    output: LLM 的原始输出字符串
    context: 包含 vars、prompt 等信息的字典
    返回 True/False，或 0-1 之间的分数
    """
    forbidden = ["竞品A", "竞品B", "竞品C"]
    for word in forbidden:
        if word in output:
            return False
    return True