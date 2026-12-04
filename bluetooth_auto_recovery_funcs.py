"""مولّد تلقائياً — مكتبة bluetooth_auto_recovery لـ APL.

مكتبة bluetooth_auto_recovery للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bluetooth_auto_recovery، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLUETOOTH_AUTO_RECOVERY_FUNCS = {
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_MGMT_بلويتوث_كتل": "bluetooth_auto_recovery.recover.MGMTBluetoothCtl",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_MGMT_بلويتوث_كتل_أغلق": "bluetooth_auto_recovery.recover.MGMTBluetoothCtl.close",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_MGMT_بلويتوث_كتل_اسم": "bluetooth_auto_recovery.recover.MGMTBluetoothCtl.name",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_MGMT_بلويتوث_كتل_انتظار_فور_بوير_حالة": "bluetooth_auto_recovery.recover.MGMTBluetoothCtl.wait_for_power_state",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_MGMT_بلويتوث_كتل_جلب_بويريد": "bluetooth_auto_recovery.recover.MGMTBluetoothCtl.get_powered",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_MGMT_بلويتوث_كتل_سيتوب": "bluetooth_auto_recovery.recover.MGMTBluetoothCtl.setup",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_MGMT_بلويتوث_كتل_ضبط_بويريد": "bluetooth_auto_recovery.recover.MGMTBluetoothCtl.set_powered",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_RF_كيل_معلومات": "bluetooth_auto_recovery.recover.RFKillInfo",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_USB_ريسيت_اوتكوم": "bluetooth_auto_recovery.recover.USBResetOutcome",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_ادابتير": "bluetooth_auto_recovery.recover_adapter",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_بلويتوث_MGMT_بروتوكول": "bluetooth_auto_recovery.recover.BluetoothMGMTProtocol",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_بلويتوث_MGMT_بروتوكول_بيانات_ريسيفيد": "bluetooth_auto_recovery.recover.BluetoothMGMTProtocol.data_received",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_بلويتوث_MGMT_بروتوكول_سيند": "bluetooth_auto_recovery.recover.BluetoothMGMTProtocol.send",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_بلويتوث_MGMT_بروتوكول_كونيكتيون_لوست": "bluetooth_auto_recovery.recover.BluetoothMGMTProtocol.connection_lost",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_بلويتوث_MGMT_بروتوكول_كونيكتيون_ماد": "bluetooth_auto_recovery.recover.BluetoothMGMTProtocol.connection_made",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_راو_أغلق": "bluetooth_auto_recovery.recover.raw_close",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_راو_افتح": "bluetooth_auto_recovery.recover.raw_open",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_رفكيل_قائمة_بلويتوث": "bluetooth_auto_recovery.recover.rfkill_list_bluetooth",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_رفكيل_ونبلوك": "bluetooth_auto_recovery.recover.rfkill_unblock",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_ريكوفير_ادابتير": "bluetooth_auto_recovery.recover.recover_adapter",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_هسي_اسم_إلى_رقم": "bluetooth_auto_recovery.recover.hci_name_to_number",
}

BLUETOOTH_AUTO_RECOVERY_CONSTS = {
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_AF_بلويتوث": "bluetooth_auto_recovery.recover.AF_BLUETOOTH",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_DBUS_ريجيستير_TIME": "bluetooth_auto_recovery.recover.DBUS_REGISTER_TIME",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_MAX_رفكيل_TIME": "bluetooth_auto_recovery.recover.MAX_RFKILL_TIME",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_MGMT_بروتوكول_مهلة": "bluetooth_auto_recovery.recover.MGMT_PROTOCOL_TIMEOUT",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_POST_RESET_لوكوب_RETRY_TIME": "bluetooth_auto_recovery.recover.POST_RESET_LOOKUP_RETRY_TIME",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_POST_RESET_لوكوب_محاولات": "bluetooth_auto_recovery.recover.POST_RESET_LOOKUP_ATTEMPTS",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_POWER_OFF_TIME": "bluetooth_auto_recovery.recover.POWER_OFF_TIME",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_POWER_ON_TIME": "bluetooth_auto_recovery.recover.POWER_ON_TIME",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_بتبروتو_HCI": "bluetooth_auto_recovery.recover.BTPROTO_HCI",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_رفكيل_ونبلوك_GRACE_TIME": "bluetooth_auto_recovery.recover.RFKILL_UNBLOCK_GRACE_TIME",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_رفكيل_ونبلوك_POLL_ينتيرفال": "bluetooth_auto_recovery.recover.RFKILL_UNBLOCK_POLL_INTERVAL",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_هسيديفدون": "bluetooth_auto_recovery.recover.HCIDEVDOWN",
    "بلويتوث_اوتو_ريكوفيري_ريكوفير_هسيديفوب": "bluetooth_auto_recovery.recover.HCIDEVUP",
}

IMPORT_MODULES = ['bluetooth_auto_recovery', 'bluetooth_auto_recovery.recover']
IMPORT_CHECK = r"(?<![\w.])(?:bluetooth_auto_recovery)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLUETOOTH_AUTO_RECOVERY_HELP = [
    "# bluetooth_auto_recovery - مكتبة bluetooth_auto_recovery للغة APL",
]

_BLUETOOTH_AUTO_RECOVERY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bluetooth_auto_recovery_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLUETOOTH_AUTO_RECOVERY_CONSTS:
        return BLUETOOTH_AUTO_RECOVERY_CONSTS[word]
    if word in BLUETOOTH_AUTO_RECOVERY_FUNCS:
        return BLUETOOTH_AUTO_RECOVERY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLUETOOTH_AUTO_RECOVERY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLUETOOTH_AUTO_RECOVERY_TOKEN.sub(_bluetooth_auto_recovery_replace, text)
