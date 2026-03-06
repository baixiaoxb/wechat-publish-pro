#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信公众号 - Markdown 转 HTML（优化版）
正确处理列表、emoji、链接等格式
"""

import re


def markdown_to_html(md_text):
    """
    将 Markdown 转换为微信公众号友好的 HTML
    
    Args:
        md_text: Markdown 文本
    
    Returns:
        str: HTML 文本
    """
    html = md_text
    
    # 1. 先处理代码块（避免被其他规则误处理）
    code_blocks = []
    def save_code_block(match):
        code_blocks.append(match.group(1))
        return f'___CODE_BLOCK_{len(code_blocks)-1}___'
    
    html = re.sub(r'```(?:\w+)?\n(.*?)```', save_code_block, html, flags=re.DOTALL)
    
    # 2. 处理标题（按顺序，从大到小）
    html = re.sub(r'^###### (.*$)', r'<h6>\1</h6>', html, flags=re.MULTILINE)
    html = re.sub(r'^##### (.*$)', r'<h5>\1</h5>', html, flags=re.MULTILINE)
    html = re.sub(r'^#### (.*$)', r'<h4>\1</h4>', html, flags=re.MULTILINE)
    html = re.sub(r'^### (.*$)', r'<h3>\1</h3>', html, flags=re.MULTILINE)
    html = re.sub(r'^## (.*$)', r'<h2>\1</h2>', html, flags=re.MULTILINE)
    html = re.sub(r'^# (.*$)', r'<h1>\1</h1>', html, flags=re.MULTILINE)
    
    # 3. 处理引用
    html = re.sub(r'^> (.*$)', r'<blockquote>\1</blockquote>', html, flags=re.MULTILINE)
    
    # 4. 处理粗体和斜体（先粗体后斜体）
    html = re.sub(r'\*\*\*(.*?)\*\*\*', r'<b><i>\1</i></b>', html)
    html = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html)
    html = re.sub(r'\*(.*?)\*', r'<em>\1</em>', html)
    html = re.sub(r'__(.*?)__', r'<strong>\1</strong>', html)
    html = re.sub(r'_(.*?)_', r'<em>\1</em>', html)
    
    # 5. 处理链接
    html = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', html)
    
    # 6. 处理图片（保留 emoji 不被误处理）
    html = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', r'<img src="\2" alt="\1" style="max-width:100%;"/>', html)
    
    # 7. 处理有序列表（改进：确保每行都是列表项）
    lines = html.split('\n')
    processed = []
    in_ordered_list = False
    list_items = []
    
    for line in lines:
        ordered_match = re.match(r'^(\d+)\.\s+(.+)$', line.strip())
        if ordered_match:
            in_ordered_list = True
            list_items.append(f'<li>{ordered_match.group(2)}</li>')
        else:
            if in_ordered_list and list_items:
                processed.append('<ol>' + ''.join(list_items) + '</ol>')
                list_items = []
                in_ordered_list = False
            processed.append(line)
    
    if list_items:
        processed.append('<ol>' + ''.join(list_items) + '</ol>')
    
    html = '\n'.join(processed)
    
    # 8. 处理无序列表（改进：确保每行都是列表项）
    lines = html.split('\n')
    processed = []
    in_unordered_list = False
    list_items = []
    
    for line in lines:
        unordered_match = re.match(r'^[-*+]\s+(.+)$', line.strip())
        if unordered_match:
            in_unordered_list = True
            list_items.append(f'<li>{unordered_match.group(1)}</li>')
        else:
            if in_unordered_list and list_items:
                processed.append('<ul>' + ''.join(list_items) + '</ul>')
                list_items = []
                in_unordered_list = False
            processed.append(line)
    
    if list_items:
        processed.append('<ul>' + ''.join(list_items) + '</ul>')
    
    html = '\n'.join(processed)
    
    # 9. 处理水平线（在列表处理后）
    html = re.sub(r'^---+$', r'<hr/>', html, flags=re.MULTILINE)
    html = re.sub(r'^\*\*\*+$', r'<hr/>', html, flags=re.MULTILINE)
    
    # 10. 处理段落（改进：不破坏已有 HTML 标签）
    lines = html.split('\n')
    processed_lines = []
    in_paragraph = False
    paragraph_content = []
    
    for line in lines:
        stripped = line.strip()
        
        # 跳过空行
        if not stripped:
            if in_paragraph and paragraph_content:
                para_text = ' '.join(paragraph_content)
                if not para_text.startswith('<'):
                    processed_lines.append(f'<p>{para_text}</p>')
                else:
                    processed_lines.extend(paragraph_content)
                paragraph_content = []
                in_paragraph = False
            processed_lines.append('')
            continue
        
        # 检查是否是 HTML 标签行
        if stripped.startswith('<h') or stripped.startswith('<ul') or stripped.startswith('<ol') or \
           stripped.startswith('<li') or stripped.startswith('<blockquote') or stripped.startswith('<hr') or \
           stripped.startswith('</'):
            if in_paragraph and paragraph_content:
                para_text = ' '.join(paragraph_content)
                if not para_text.startswith('<'):
                    processed_lines.append(f'<p>{para_text}</p>')
                else:
                    processed_lines.extend(paragraph_content)
                paragraph_content = []
                in_paragraph = False
            processed_lines.append(stripped)
        else:
            in_paragraph = True
            paragraph_content.append(stripped)
    
    # 处理剩余的段落
    if paragraph_content:
        para_text = ' '.join(paragraph_content)
        if not para_text.startswith('<'):
            processed_lines.append(f'<p>{para_text}</p>')
        else:
            processed_lines.extend(paragraph_content)
    
    html = '\n'.join(processed_lines)
    
    # 11. 恢复代码块
    for i, code in enumerate(code_blocks):
        # 代码块转义
        code = code.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        html = html.replace(f'___CODE_BLOCK_{i}___', f'<pre><code>{code}</code></pre>')
    
    # 12. 包裹在 section 中
    if not html.strip().startswith('<section'):
        html = f'<section>{html}</section>'
    
    return html


def test_conversion():
    """测试转换功能"""
    test_md = """
# 标题 1

## 标题 2

### 标题 3

这是普通段落。

**粗体文本** 和 *斜体文本*

> 引用内容

- 列表项 1
- 列表项 2
- 列表项 3

1. 有序 1
2. 有序 3

[链接文本](https://example.com)

![图片描述](https://example.com/image.jpg)

---

代码块：

```python
print("Hello")
```
"""
    
    html = markdown_to_html(test_md)
    print(html)


if __name__ == "__main__":
    test_conversion()
