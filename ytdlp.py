import yt_dlp
import ffmpeg


# def download_video(video_url: str, output_path: str = './downloads/%(title)s.%(ext)s'):
def download_video(video_url: str, output_path: str = r'E:\ytdlp\video\youtube.mp4'):

    """
    使用 yt-dlp 下载视频，支持多平台，确保视频无水印和高清。

    :param video_url: 视频链接
    :param output_path: 下载路径和文件名模板
    """

    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',  # 最好的视频和音频，自动合并
        'outtmpl': output_path,  # 输出路径
        'noplaylist': True,  # 仅下载单个视频
        'cookiefile':'youtube.com_cookies.txt',
        'quiet': False,  # 显示日志
        'no_warnings': True,  # 禁用警告
        'merge_output_format': 'mp4',  # 输出格式为mp4
        'postprocessors': [{  # 下载后处理，确保无水印
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4'
              # 转换为 mp4 格式
        }],
    }
    # 配置下载选项
    # ydl_opts = {
    #     'format': 'bestvideo+bestaudio/best',  # 最好的视频和音频，自动合并
    #     'outtmpl': output_path,  # 输出路径
    #     'noplaylist': True,  # 仅下载单个视频
    #     'quiet': False,  # 显示日志
    #     'no_warnings': True,  # 禁用警告
    #     'merge_output_format': 'mp4',  # 输出格式为mp4
    #     'postprocessors': [{  # 下载后处理，确保无水印
    #         'key': 'FFmpegVideoConvertor',
    #         'preferredformat': 'mp4',  # 转换为 mp4 格式
    #     }],
    # }

    # 使用 yt-dlp 下载视频
    ydl = yt_dlp.YoutubeDL(ydl_opts)
    ydl.download([video_url])

    # with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    #     ydl.download([video_url])
# '__Secure-3PAPISID=fe6y-mp134DJ-zEn/Ah58DWm8e6J7JopJq; PREF=f4=4000000&tz=Asia.Shanghai&f7=100'
    return 0
if __name__ == "__main__":
    # 输入视频链接
    # video_url = input("请输入视频链接：")
    video_url = 'https://www.youtube.com/shorts/omZTNd8kCVo'

    # 下载视频
    # try:
    download_video(video_url)
        # print("视频下载完成！")
    # except Exception as e:
    #     print(f"下载失败，错误信息：{e}")

# def download_videos(video_urls: list, output_path: str = './downloads/%(title)s.%(ext)s'):
#     for video_url in video_urls:
#         download_video(video_url, output_path)
# if __name__ == "__main__":
#     video_urls = [
#         'https://www.youtube.com/watch?v=example1',
#         'https://www.bilibili.com/video/example2',
#         # 更多视频链接...
#     ]
#     download_videos(video_urls)