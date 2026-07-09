import os

DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
DEEPSEEK_MODEL = os.environ.get("DEEPSEEK_MODEL", "deepseek-chat")
DEEPSEEK_BASE_URL = os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")

ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "teamflow2026")

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
KB_DIR = os.path.join(DATA_DIR, "kb")
CONFIG_DIR = os.path.join(DATA_DIR, "config")

AGENT_CONFIG_PATH = os.path.join(CONFIG_DIR, "agent_config.json")
