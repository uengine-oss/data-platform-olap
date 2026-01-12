#!/usr/bin/env python3
"""Git 히스토리에서 시크릿 제거 스크립트"""
import re
import sys

def fix_config_file(content):
    """config.py 파일에서 시크릿 제거"""
    # OpenAI API Key 라인 수정 (여러 줄 포함)
    pattern1 = r'openai_api_key: str = os\.getenv\(\s*"OPENAI_API_KEY",\s*"[^"]+"\s*\)'
    replacement1 = 'openai_api_key: str = os.getenv("OPENAI_API_KEY", "")'
    content = re.sub(pattern1, replacement1, content, flags=re.MULTILINE)
    
    # 여러 줄로 된 OpenAI API Key 패턴 (개행 포함)
    pattern1b = r'openai_api_key: str = os\.getenv\(\s*\n\s*"OPENAI_API_KEY",\s*\n\s*"[^"]+"\s*\n\s*\)'
    replacement1b = 'openai_api_key: str = os.getenv("OPENAI_API_KEY", "")'
    content = re.sub(pattern1b, replacement1b, content, flags=re.MULTILINE)
    
    # Neo4j password 라인 수정
    pattern2 = r'neo4j_password: str = os\.getenv\("NEO4J_PASSWORD",\s*"[^"]+"\)'
    replacement2 = 'neo4j_password: str = os.getenv("NEO4J_PASSWORD", "")'
    content = re.sub(pattern2, replacement2, content)
    
    return content

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: fix_secrets.py <file_path>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        fixed_content = fix_config_file(content)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(fixed_content)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

