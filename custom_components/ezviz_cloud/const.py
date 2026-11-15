"""Const for the EZVIZ Cloud (CN) integration."""

DOMAIN = "ezviz_cloud"
NAME = "EZVIZ Cloud (CN)"

API_HOST = "api.ys7.com"

CONF_ACCOUNT = "account"
CONF_PASSWORD = "password"
CONF_SERIAL = "serial"
CONF_TOKEN = "token"
CONF_FEATURE_CODE = "feature_code"

PRIVACY_SWITCH_TYPE = 7
PRIVACY_CHANNEL = 0  # 实测：enable=1 只在 channel 0 生效
SCAN_INTERVAL = 30

DEFAULT_PTZ_MS = 300
DEFAULT_PTZ_SPEED = 5
PTZ_DIRECTIONS = ("up", "down", "left", "right")


# 萤石把「设备绑定」绑在 featureCode（终端指纹）上。HA 从物理机迁到虚拟机后
# MAC 变化 → featureCode 变化 → 云端把新终端当陌生设备，强制短信验证码；
# 而短信接口长期 1450，于是永远登录不上。固定成最初绑定的终端指纹即可。
DEFAULT_FEATURE_CODE = "c53461f02a4de666bf5ea1ed2b5f20f5"
