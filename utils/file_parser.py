import re

def extract_files_from_markdown(text):
    """
    从 Markdown 文本中提取代码文件。
    查找格式:
    File: <filename>
    ```<language>
    <code>
    ```
    
    返回: 字典 {filename: content}
    """
    files = {}
    
    # 正则匹配: 
    # 1. "File: filename" (忽略大小写, 允许前后空格)
    # 2. 换行
    # 3. ``` (语言可选)
    # 4. 内容 (非贪婪匹配)
    # 5. ```
    pattern = r"File:\s*([a-zA-Z0-9_./\-\\ ]+).*?\n```[a-zA-Z0-9]*\n(.*?)```"
    
    matches = re.finditer(pattern, text, re.DOTALL | re.IGNORECASE)
    
    for match in matches:
        filename = match.group(1).strip()
        content = match.group(2)
        files[filename] = content
        
    return files
