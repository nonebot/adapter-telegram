from pydantic import Field, BaseModel, ConfigDict


class BotConfig(BaseModel):
    """
    Telegram Bot 配置类

    :配置项:
      - ``token``: telegram bot token
      - ``api_server``: 自定义 API 服务器
      - ``is_test``: 是否为 Telegram 测试服务器中的机器人
      - ``is_webhook``: 是否使用 webhook

    """

    token: str
    api_server: str = "https://api.telegram.org/"
    is_test: bool = False
    is_webhook: bool = False

    def build_url(self, path: str, *, file: bool = False) -> str:
        """构造 Bot API 请求或文件下载地址。"""
        prefix = "file/bot" if file else "bot"
        test = "/test" if self.is_test else ""
        return f"{self.api_server.rstrip('/')}/{prefix}{self.token}{test}/{path}"


class AdapterConfig(BaseModel):
    """
    Telegram Adapter 配置类

    :配置项:

      - ``proxy``: 自定义代理
      - ``telegram_bots`` 机器人单独配置
      - ``telegram_webhook_url``: 自定义 webhook url
    """

    proxy: str | None = Field(default=None, alias="telegram_proxy")
    telegram_bots: list["BotConfig"] = []
    telegram_webhook_url: str | None = None
    model_config: ConfigDict = ConfigDict(
        extra="ignore",
        populate_by_name=True,
    )
