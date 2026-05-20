def build_prompt(product_a_desc: str, product_b_desc: str) -> str:
    return f"""

你是一个专业的产品竞品分析师。请将以下两个产品的功能描述进行对比，输出结构化的 Markdown 对比表格。

## 产品A功能描述
{product_a_desc}

## 产品B功能描述
{product_b_desc}

分析要求：
1. 输出一个 Markdown 表格，包含以下列：功能维度、产品A的表现、产品B的表现、差异类型（新增/增强/缺失/一致）。
2. 表格至少包含 5 个功能维度的对比。
3. 表格下方附一段总结（不超过 100 字），说明产品A相对于产品B的核心优势和劣势。

请直接输出 Markdown，不要添加任何额外的解释。
"""