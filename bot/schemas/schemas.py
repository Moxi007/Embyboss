import json
import os
from pydantic import BaseModel, Field, PrivateAttr
from typing import List, Optional, Union

# 嵌套式的数据设计，规范数据 config.json

MAX_INT_VALUE = 2147483647  # 2^31 - 1
MIN_INT_VALUE = -2147483648  # -2^31

class ExDate(BaseModel):
    mon: int = 30
    sea: int = 90
    half: int = 180
    year: int = 365
    used: int = 0
    unused: int = -1
    code: str = 'code'
    link: str = 'link'


# class UserBuy(BaseModel):
#     stat: StrictBool
#
#     # 转换 字符串为布尔
#     @field_validator('stat', mode='before')
#     def convert_to_bool(cls, v):
#         if isinstance(v, str):
#             return v.lower() == 'y'
#         return v
#
#     text: bool
#     button: List[str]


class Open(BaseModel):
    stat: bool
    open_us: int = 30
    all_user: int
    timing: int = 0
    tem: Optional[int] = 0
    # allow_code: StrictBool
    # @field_validator('allow_code', mode='before')
    # def convert_to_bool(cls, v):
    #     if isinstance(v, str):
    #         return v.lower() == 'y'
    #     return v

    checkin: bool
    checkin_lv: Optional[str] = 'd'
    exchange: bool
    whitelist: bool
    reborn: bool = False
    invite: bool
    invite_lv: Optional[str] = 'b'
    leave_ban: bool
    uplays: bool = True
    bindtg: bool = True
    checkin_reward: Optional[List[int]] = [1, 10]
    exchange_cost: int = 300
    whitelist_cost: int = 9999
    invite_cost: int = 1000
    srank_cost: int = 5

    # 每次创建 Open 对象时被重置为 0
    def __init__(self, **data):
        super().__init__(**data)
        self.timing = 0


class Ranks(BaseModel):
    logo: str = "SAKURA"
    backdrop: bool = False


class Schedall(BaseModel):
    dayrank: bool = True
    weekrank: bool = True
    dayplayrank: bool = False
    weekplayrank: bool = True
    check_ex: bool = True
    low_activity: bool = False
    low_activity_watch_hours: int = 1
    day_ranks_message_id: int = 0
    week_ranks_message_id: int = 0
    restart_chat_id: int = 0
    restart_msg_id: int = 0
    backup_db: bool = True

    def __init__(self, **data):
        super().__init__(**data)
        if self.day_ranks_message_id == 0 or self.week_ranks_message_id == 0:
            if os.path.exists("log/rank.json"):
                with open("log/rank.json", "r") as f:
                    i = json.load(f)
                    self.day_ranks_message_id = i.get("day_ranks_message_id", 0)
                    self.week_ranks_message_id = i.get("week_ranks_message_id", 0)


class Proxy(BaseModel):
    scheme: Optional[str] = ""  # "socks4", "socks5" and "http" are supported
    hostname: Optional[str] = ""
    port: Optional[int] = None
    username: Optional[str] = ""
    password: Optional[str] = ""


class MP(BaseModel):
    status: bool = False
    url: Optional[str] = ""
    username: Optional[str] = ""
    password: Optional[str] = ""
    access_token: Optional[str] = ""
    price: int = 1
    download_log_chatid: Optional[int] = None
    lv: Optional[str] = "b"

class AutoUpdate(BaseModel):
    status: bool = True
    git_repo: Optional[str] = "cuteys/Sakura_embyboss"  # github仓库名/魔改的请填自己的仓库
    git_branch: Optional[str] = "beta"  # 可选：默认拉取的分支名
    commit_sha: Optional[str] = None  # 最近一次commit
    up_description: Optional[str] = None  # 更新描述

class CloudflareTurnstile(BaseModel):
    site_key: Optional[str] = ""
    secret_key: Optional[str] = ""

class GooglereCAPTCHAv3(BaseModel):
    site_key: Optional[str] = ""
    secret_key: Optional[str] = ""

class LogToTG(BaseModel):
    bot_token: Optional[str] = ""
    chat_id: Optional[str] = ""
    checkin_thread_id: Optional[str] = ""
    login_thread_id: Optional[str] = ""
    play_thread_id: Optional[str] = ""
    ignore_users: Optional[List[str]] = []

class RedisConfig(BaseModel):
    host: Optional[str] = "localhost"
    port: Optional[int] = 6379
    db: Optional[int] = 5
    password: Optional[str] = ""
    decode_responses:  bool = True

class API(BaseModel):
    status: bool = False  # 默认关闭
    http_url: Optional[str] = "0.0.0.0"
    http_port: Optional[int] = 8838
    webapp_url: Optional[str] = ""
    singing_secret: Optional[str] = "dCQ9Su6Bez3pQCY6TPiz4Dx69sGWVyVtBBI7sZ3b1zCkqMAZhi"
    allow_origins: Optional[List[Union[str, int]]] = None
    cloudflare_turnstile: Optional[CloudflareTurnstile] = Field(default_factory=CloudflareTurnstile)
    google_recaptcha_v3: Optional[GooglereCAPTCHAv3] = Field(default_factory=GooglereCAPTCHAv3)
    log_to_tg: Optional[LogToTG] = Field(default_factory=LogToTG)
    redis: Optional[RedisConfig] = Field(default_factory=RedisConfig)
    emby_whitelist_line_host: List[str] = []

    def __init__(self, **data):
        super().__init__(**data)
        if self.allow_origins is None:
            self.allow_origins = ["*"]
            # 如果未设置，默认为 ["*"]，为了安全可以设置成本机ip&反代的域名，列表可包含多个
class RedEnvelope(BaseModel):
    status: bool = True  # 是否开启红包
    allow_private: bool = True # 是否允许专属红包

class Game(BaseModel):
    rob_open: bool = True
    bet_open: bool = True
    bet_no_emby: bool = False
    rob_no_emby: bool = False
    magnification: int = 1
    # 21点游戏配置
    g21_open: bool = True  # 21点游戏开关
    g21_no_emby: bool = False  # 21点允许无Emby账号参与
    g21_min_bet: int = 1  # 21点最小下注金额
    g21_max_bet: int = 10000  # 21点最大下注金额
    g21_timeout: int = 60  # 21点超时时间（秒）

class Config(BaseModel):
    bot_name: str
    bot_token: str
    owner_api: int
    owner_hash: str
    owner: int
    group: List[int]
    main_group: str
    chanel: str
    bot_photo: str
    open: Open
    admins: Optional[List[int]] = []
    money: str
    emby_api: str
    emby_url: str
    emby_block: Optional[List[str]] = []
    emby_line: str
    emby_whitelist_line: Optional[str] = ""
    extra_emby_libs: Optional[List[str]] = []
    db_host: str
    db_user: str
    db_pwd: str
    db_name: str
    db_port: int = 3306
    tz_ad: Optional[str] = None
    tz_api: Optional[str] = None
    tz_id: Optional[List[Union[int, str]]] = []  # int for Nezha, str (UUID) for Komari
    tz_version: Optional[str] = "v0"  # "v0" for Nezha V0, "v1" for Nezha V1, "komari" for Komari
    tz_username: Optional[str] = None  # V1 API only
    tz_password: Optional[str] = None  # V1 API only
    ranks: Ranks
    schedall: Schedall
    db_is_docker: bool = False
    db_docker_name: str = "mysql"
    db_backup_dir: str = "./db_backup"
    db_backup_maxcount: int = 7
    # another_line: Optional[List[str]] = []
    # 如果使用的是 Python 3.10+ ，|运算符能用
    # w_anti_channel_ids: Optional[List[str | int]] = []
    w_anti_channel_ids: Optional[List[Union[str, int]]] = []
    proxy: Optional[Proxy] = Proxy()
    # kk指令中赠送资格的天数
    kk_gift_days: int = 30
    # 是否狙杀皮套人
    fuxx_pitao: bool = True
    # 活跃检测天数，默认21天
    activity_check_days: int = 21
    # 封存账号天数，默认5天
    freeze_days: int = 5
    # 新建用户的 Webhook 推送的基础地址 (例如 http://172.18.0.1:8889)
    webhook_url: Optional[str] = ""
    # 白名单用户专属的emby线路
    emby_whitelist_line: Optional[str] = None
    # 被拦截的user-agent模式列表
    blocked_clients: Optional[List[str]] = None
    # 是否在检测到可疑客户端时终止会话
    client_filter_terminate_session: bool = True
    # 是否在检测到可疑客户端时封禁用户
    client_filter_block_user: bool = False
    # 并发播放会话数限制，0表示不限制，超过该值时自动封禁用户
    max_concurrent_sessions: int = 0
    moviepilot: MP = Field(default_factory=MP)
    auto_update: AutoUpdate = Field(default_factory=AutoUpdate)
    red_envelope: RedEnvelope = Field(default_factory=RedEnvelope)
    api: API = Field(default_factory=API)
    game: Game = Field(default_factory=Game)

    # 用于追踪 config.json 文件的修改时间戳，自动检测外部编辑（Pydantic v2 PrivateAttr）
    _config_mtime: float = PrivateAttr(default=0.0)

    def __init__(self, **data):
        super().__init__(**data)
        if self.owner in self.admins:
            self.admins.remove(self.owner)
        # 记录初始化时的文件修改时间
        try:
            self._config_mtime = os.path.getmtime("config.json")
        except OSError:
            pass

    @classmethod
    def load_config(cls):
        with open("config.json", "r", encoding="utf-8") as f:
            config = json.load(f)
            return cls(**config)

    def save_config(self):
        with open("config.json", "w", encoding="utf-8") as f:
            json.dump(self.model_dump(), f, indent=4, ensure_ascii=False)
        # 保存后更新 mtime，避免自己写的变更触发重载
        try:
            self._config_mtime = os.path.getmtime("config.json")
        except OSError:
            pass

    def reload_from_file(self) -> bool:
        """
        从磁盘重新读取 config.json 并原地更新当前对象的所有属性。
        返回 True 表示发现变更并已重载，False 表示无变更。
        保持同一个 config 对象引用不变，所有代码里的 config.xxx 立即生效。
        """
        try:
            current_mtime = os.path.getmtime("config.json")
        except OSError:
            return False

        if current_mtime <= self._config_mtime:
            return False  # 文件没有变化

        try:
            with open("config.json", "r", encoding="utf-8") as f:
                new_data = json.load(f)

            # 用新数据构建一个临时的 Config 对象来验证格式
            new_config = Config(**new_data)

            # 原地更新当前对象的所有字段
            for field_name in self.model_fields:
                setattr(self, field_name, getattr(new_config, field_name))

            self._config_mtime = current_mtime
            return True
        except Exception:
            return False


class Yulv(BaseModel):
    wh_msg: List[str]
    red_bag: List[str]
    white_list: List[str]

    @classmethod
    def load_yulv(cls):
        with open("bot/func_helper/yvlu.json", "r", encoding="utf-8") as f:
            yulv = json.load(f)
            return cls(**yulv)
