# import subprocess
# import sys
# import socket
# import json

# class YouTubeDownloader:
#     def __init__(self, proxy_port=None, yt_dlp_path=None, ffmpeg_path=None):
#         self.proxy_port = proxy_port or self._detect_proxy_port()
#         if not self.proxy_port:
#             raise Exception("未找到可用的代理端口，请确保代理软件已运行")
        
#         self.yt_dlp_path = yt_dlp_path
#         self.ffmpeg_path = r"F:\Program Files (x86)\ffmpeg-2026-04-06-git-7fd2be97b9-essentials_build\bin"
#         self.proxy_url = f"http://127.0.0.1:{self.proxy_port}"
        
#         print(f"✓ 使用代理端口: {self.proxy_port}")
 
#     def _detect_proxy_port(self):
#         """自动检测代理端口"""
#         common_ports = [9876, 8888, 7890, 7891, 10808, 10809, 1080, 8118]
        
#         for port in common_ports:
#             sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#             sock.settimeout(1)
#             try:
#                 if sock.connect_ex(('127.0.0.1', port)) == 0:
#                     return port
#             except:
#                 pass
#             finally:
#                 sock.close()
#         return None
    
#     def download_video(self, url, quality="1080"):
#         """下载视频（自动使用 FFmpeg）"""
#         quality_map = {
#             "best": "bestvideo+bestaudio/best",
#             "1080": "bestvideo[height<=1080]+bestaudio/best[height<=1080]",
#             "720": "bestvideo[height<=720]+bestaudio/best[height<=720]",
#             "480": "bestvideo[height<=480]+bestaudio/best[height<=480]",
#         }
        
#         format_str = quality_map.get(quality, quality_map["1080"])
        
#         options = [
#             '-f', format_str,
#             '--merge-output-format', 'mp4',
#             '--embed-metadata'
#         ]
        
#         # 关键：明确指定 FFmpeg 路径
#         if self.ffmpeg_path:
#             options.extend(['--ffmpeg-location', self.ffmpeg_path])
        
#         print(f"下载 {quality} 质量视频...")
#         return self.download(url, options)
    
#     def download(self, url, options=None):
#         """通用下载方法"""
#         if not self.yt_dlp_path:
#             raise Exception("请指定 yt-dlp.exe 的路径")
        
#         cmd_parts = [self.yt_dlp_path, '--proxy', self.proxy_url]
        
#         if options:
#             cmd_parts.extend(options)
        
#         cmd_parts.append(url)
#         cmd = ' '.join(f'"{p}"' for p in cmd_parts)
        
#         return self._execute(cmd)
    
#     def get_info(self, url):
#         """获取视频信息"""
#         if not self.yt_dlp_path:
#             raise Exception("请指定 yt-dlp.exe 的路径")
        
#         cmd = f'"{self.yt_dlp_path}" --proxy {self.proxy_url} -j "{url}"'
        
#         try:
#             result = subprocess.run(
#                 cmd,
#                 capture_output=True,
#                 text=True,
#                 shell=True,
#                 timeout=30
#             )
            
#             if result.returncode == 0:
#                 return json.loads(result.stdout)
#             else:
#                 print(f"获取信息失败: {result.stderr}")
#                 return None
#         except Exception as e:
#             print(f"错误: {e}")
#             return None
    
#     def _execute(self, cmd):
#         """执行命令"""
#         print(f"执行: {cmd}")
#         print("-" * 50)
        
#         try:
#             process = subprocess.Popen(
#                 cmd,
#                 stdout=subprocess.PIPE,
#                 stderr=subprocess.STDOUT,
#                 text=True,
#                 shell=True,
#                 bufsize=1,
#                 universal_newlines=True
#             )
            
#             for line in process.stdout:
#                 print(line, end='')
#                 sys.stdout.flush()
            
#             process.wait(timeout=600)
            
#             if process.returncode == 0:
#                 print("\n✓ 完成")
#                 return True
#             else:
#                 print(f"\n✗ 失败，返回码: {process.returncode}")
#                 return False
                
#         except subprocess.TimeoutExpired:
#             process.kill()
#             print("\n✗ 超时")
#             return False
#         except Exception as e:
#             print(f"\n✗ 错误: {e}")
#             return False


# # 使用示例
# if __name__ == "__main__":

#     #替换为你的实际路径
#     yt_dlp_path = r"D:\Program Files\python3.10.11\Scripts\yt-dlp.exe"

#     # 创建下载器，明确指定 FFmpeg 路径
#     downloader = YouTubeDownloader(yt_dlp_path=yt_dlp_path)
    
#     url = "https://youtu.be/N2FuBSyPnKU?si=yOeV0_blhGoDa19Y"
    
#     # 下载视频
#     downloader.download_video(url, quality="1080")
    
import subprocess
import sys
import socket
import json
import os  # 新增：用于处理路径和创建目录

class YouTubeDownloader:
    def __init__(self, proxy_port=None, yt_dlp_path=None, ffmpeg_path=None, output_dir=None):
        self.proxy_port = proxy_port or self._detect_proxy_port()
        if not self.proxy_port:
            raise Exception("未找到可用的代理端口，请确保代理软件已运行")
        
        self.yt_dlp_path = yt_dlp_path
        self.ffmpeg_path = ffmpeg_path or r"F:\Program Files (x86)\ffmpeg-2026-04-06-git-7fd2be97b9-essentials_build\bin"
        self.proxy_url = f"http://127.0.0.1:{self.proxy_port}"
        self.output_dir = output_dir  # 新增：保存输出目录
        
        print(f"✓ 使用代理端口: {self.proxy_port}")
        if self.output_dir:
            print(f"✓ 下载目录: {self.output_dir}")
 
    def _detect_proxy_port(self):
        """自动检测代理端口"""
        common_ports = [9876, 8888, 7890, 7891, 10808, 10809, 1080, 8118]
        
        for port in common_ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            try:
                if sock.connect_ex(('127.0.0.1', port)) == 0:
                    return port
            except:
                pass
            finally:
                sock.close()
        return None
    
    def download_video(self, url, quality="1080"):
        """下载视频（自动使用 FFmpeg）"""
        quality_map = {
            "best": "bestvideo+bestaudio/best",
            "1080": "bestvideo[height<=1080]+bestaudio/best[height<=1080]",
            "720": "bestvideo[height<=720]+bestaudio/best[height<=720]",
            "480": "bestvideo[height<=480]+bestaudio/best[height<=480]",
        }
        
        format_str = quality_map.get(quality, quality_map["1080"])
        
        options = [
            '-f', format_str,
            '--merge-output-format', 'mp4',
            '--embed-metadata'
        ]
        
        # 关键：明确指定 FFmpeg 路径
        if self.ffmpeg_path:
            options.extend(['--ffmpeg-location', self.ffmpeg_path])
        
        # 新增：如果指定了输出目录，则添加 -o 参数
        if self.output_dir:
            os.makedirs(self.output_dir, exist_ok=True)  # 确保目录存在
            output_template = os.path.join(self.output_dir, '%(title)s.%(ext)s')
            options.extend(['-o', output_template])
        
        print(f"下载 {quality} 质量视频...")
        return self.download(url, options)
    
    def download(self, url, options=None):
        """通用下载方法"""
        if not self.yt_dlp_path:
            raise Exception("请指定 yt-dlp.exe 的路径")
        
        cmd_parts = [self.yt_dlp_path, '--proxy', self.proxy_url]
        
        if options:
            cmd_parts.extend(options)
        
        cmd_parts.append(url)
        cmd = ' '.join(f'"{p}"' for p in cmd_parts)
        
        return self._execute(cmd)
    
    def get_info(self, url):
        """获取视频信息"""
        if not self.yt_dlp_path:
            raise Exception("请指定 yt-dlp.exe 的路径")
        
        cmd = f'"{self.yt_dlp_path}" --proxy {self.proxy_url} -j "{url}"'
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                shell=True,
                timeout=30
            )
            
            if result.returncode == 0:
                return json.loads(result.stdout)
            else:
                print(f"获取信息失败: {result.stderr}")
                return None
        except Exception as e:
            print(f"错误: {e}")
            return None
    
    def _execute(self, cmd):
        """执行命令"""
        print(f"执行: {cmd}")
        print("-" * 50)
        
        try:
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                shell=True,
                bufsize=1,
                universal_newlines=True
            )
            
            for line in process.stdout:
                print(line, end='')
                sys.stdout.flush()
            
            process.wait(timeout=600)
            
            if process.returncode == 0:
                print("\n✓ 完成")
                return True
            else:
                print(f"\n✗ 失败，返回码: {process.returncode}")
                return False
                
        except subprocess.TimeoutExpired:
            process.kill()
            print("\n✗ 超时")
            return False
        except Exception as e:
            print(f"\n✗ 错误: {e}")
            return False


# 使用示例
if __name__ == "__main__":
    # 替换为你的实际路径
    yt_dlp_path = r"D:\Program Files\python3.10.11\Scripts\yt-dlp.exe"
    
    # 创建下载器，指定输出目录（新增参数）
    downloader = YouTubeDownloader(
        yt_dlp_path=yt_dlp_path,
        output_dir=r"F:\mydownloads"   # 指定下载路径
    )
    
    url = "https://youtu.be/0NZS56pi3bo?si=W6XYn-6hyYXOTfN1"
    
    # 下载视频
    downloader.download_video(url, quality="1080")