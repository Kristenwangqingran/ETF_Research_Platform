from pathlib import Path

from config import TEMP_DIR
from datasource.download import CSIndexDownloader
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

    # 临时目录
    Path(TEMP_DIR).mkdir(exist_ok=True)

    save_path = f"{TEMP_DIR}/{target['index_code']}.xls"

    downloader.download_excel(
        target["index_code"],
        save_path
    )

    print("下载完成")


if __name__ == "__main__":
    main()