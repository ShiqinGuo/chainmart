import os
import sys
from pathlib import Path


def main():
    # 确保项目根目录在PYTHONPATH中
    base_dir = Path(__file__).resolve().parent
    sys.path.insert(0, str(base_dir))

    # 指定Django配置模块
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "myproject.settings")

    # 启动Django开发服务器
    from django.core.management import execute_from_command_line
    # 固定监听地址与端口，如需修改端口可手动改这里
    execute_from_command_line([sys.argv[0], "runserver", "127.0.0.1:8000"])  

if __name__ == "__main__":
    main()
    
    
    
    