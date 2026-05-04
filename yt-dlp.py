import subprocess
import os

# # 在cmd中运行：yt-dlp.exe --print-traffic --verbose https://youtu.be/IrvAZE9PXzQ 2>&1 | findstr /i "proxy"
# # 可得到：[debug] Proxy map: {'http': 'http://127.0.0.1:9876', 'https': 'http://127.0.0.1:9876', 'ftp': 'http://127.0.0.1:9876'}

os.environ['HTTP_PROXY'] = 'http://127.0.0.1:9876'
os.environ['HTTPS_PROXY'] = 'http://127.0.0.1:9876'

url = "https://youtu.be/C0WQ5I9YOYQ?si=EnmkGq5v-dYDiWwK"
result = subprocess.run(f'yt-dlp.exe "{url}"', shell=True)



# import os
# import subprocess

# # 设置代理（如果需要）
# os.environ['HTTP_PROXY'] = 'http://127.0.0.1:9876'
# os.environ['HTTPS_PROXY'] = 'http://127.0.0.1:9876'

# url = "https://www.youtube.com/watch?v=uj5rKS4Awa8"

# # 方法一：直接从 Chrome 浏览器提取 cookies（推荐）
# # 添加 --sleep-interval 避免请求过快被封
# cmd = f'yt-dlp.exe --cookies cookies.txt --sleep-interval 5 "{url}"'
# result = subprocess.run(cmd, shell=True)


