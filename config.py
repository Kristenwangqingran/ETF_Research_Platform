"""
项目配置文件
"""

# ==========================
# 中证指数
# ==========================

BASE_URL = "https://www.csindex.com.cn"

SEARCH_API = "/csindex-home/index-list/search-result-about-index"

DOWNLOAD_BASE_URL = (
    "https://oss-ch.csindex.com.cn/"
    "static/html/csindex/public/uploads/file/autofile/indicator"
)

# ==========================
# 网络请求
# ==========================

REQUEST_TIMEOUT = 30

# ==========================
# 临时文件
# ==========================

TEMP_DIR = "./temp"

# ==========================
# SQLite
# ==========================

DATABASE_PATH = "./database/etf.db"