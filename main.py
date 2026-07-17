from pathlib import Path

from config import TEMP_DIR
from datasource.csindex import CSIndexDownloader
# from database.db import Database


def main():

    downloader = CSIndexDownloader()

    # 搜索指数
    index_list = downloader.search_index("消费")

    if not index_list:
        print("没有找到指数")
        return

    target = index_list[0]

    print(target)
    file_path = downloader.download_excel(target["index_code"],target["index_name"])

    # 临时目录
    if file_path is None:
        print("下载失败")
        return
    print(file_path)
    return file_path


if __name__ == "__main__":
    main()