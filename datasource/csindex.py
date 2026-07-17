# 下载中证数据
import os

import requests
from config import (
    BASE_URL,
    SEARCH_API,
    DOWNLOAD_BASE_URL,
    REQUEST_TIMEOUT,
)


class CSIndexDownloader():
    def _request(self, url, params=None, timeout=REQUEST_TIMEOUT):
        """
        统一发送 GET 请求
        """

        try:
            response = requests.get(
                url=url,
                params=params,
                timeout=30
            )

            response.raise_for_status()

            return response

        except requests.exceptions.Timeout:
            print("请求超时")
            return None

        except requests.exceptions.HTTPError as e:
            print(f"HTTP错误：{e}")
            return None

        except requests.exceptions.RequestException as e:
            print(f"网络错误：{e}")
            return None

    def search_index(self, industry_name: str):
        url = BASE_URL + SEARCH_API

        params = {
            "searchInput": industry_name,
            "pageNum": 1,
            "pageSize": 5
        }
        response = self._request(url, params=params)

        response.raise_for_status()
        if response is None:
            return []
        data = response.json()
        industry_data = data.get("data", [])

        result = []

        # 指数的code和名称
        for item in industry_data:
            result.append({
                "index_code": item["indexCode"],
                "index_name": item["indexName"],
                "category": item["indexClassify"],
                "publish_date": item["publishDate"]
            })
        return result

    def get_download_url(self, index_code):
        return f"{DOWNLOAD_BASE_URL}/{index_code}indicator.xls"

    def download_excel(self, index_code: str, index_name: str):
        """
        下载估值Excel
        :param index_code:
        :param save_path:
        :return: 下载后文件路径
        """

        url = self.get_download_url(index_code)
        response = self._request(url)

        if response is None:
            return None
        # 创建temp 目录
        os.makedirs("temp", exist_ok=True)

        # 文件名安全处理
        safe_name = (
            index_name.replace("/", "_").replace("\\", "_").replace(" ", "_")
        )

        filename = f"{index_code}_{safe_name}.xls"

        save_path = os.path.join("temp", filename)

        with open(save_path, 'wb') as f:
            f.write(response.content)

        print(f"Download Success: {save_path}")
        return index_code,safe_name,save_path
