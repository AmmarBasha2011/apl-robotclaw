"""مولّد تلقائياً — مكتبة robotclaw لـ APL.

مكتبة robotclaw للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية robotclaw، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBOTCLAW_FUNCS = {
    "روبوتكلاو_روبوت_إعداد_جوينت_إعداد": "robotclaw.robot_config.JointConfig",
    "روبوتكلاو_روبوت_إعداد_جوينت_إعداد_ابلي_ديريكتيون": "robotclaw.robot_config.JointConfig.apply_direction",
    "روبوتكلاو_روبوت_إعداد_جوينت_إعداد_ونابلي_ديريكتيون": "robotclaw.robot_config.JointConfig.unapply_direction",
    "روبوتكلاو_روبوت_إعداد_روبوت_إعداد": "robotclaw.robot_config.RobotConfig",
    "روبوتكلاو_روبوت_إعداد_روبوت_إعداد_إلى_قاموس": "robotclaw.robot_config.RobotConfig.to_dict",
    "روبوتكلاو_روبوت_إعداد_روبوت_إعداد_جلب_جوينت": "robotclaw.robot_config.RobotConfig.get_joint",
    "روبوتكلاو_روبوت_إعداد_روبوت_إعداد_حمّل": "robotclaw.robot_config.RobotConfig.load",
    "روبوتكلاو_روبوت_إعداد_روبوت_إعداد_ساف": "robotclaw.robot_config.RobotConfig.save",
    "روبوتكلاو_روبوت_إعداد_روبوت_إعداد_فروم_قاموس": "robotclaw.robot_config.RobotConfig.from_dict",
    "روبوتكلاو_روبوت_إعداد_ليج_إعداد": "robotclaw.robot_config.LegConfig",
    "روبوتكلاو_روبوت_إعداد_ليج_إعداد_جلب_جوينت": "robotclaw.robot_config.LegConfig.get_joint",
    "روبوتكلاو_روبوت_روبوت": "robotclaw.robot.Robot",
    "روبوتكلاو_روبوت_روبوت_جلب_بوسيتيونس": "robotclaw.robot.Robot.get_positions",
    "روبوتكلاو_روبوت_روبوت_جو_هوم": "robotclaw.robot.Robot.go_home",
    "روبوتكلاو_روبوت_روبوت_حمّل_كل": "robotclaw.robot.Robot.load_all",
    "روبوتكلاو_روبوت_روبوت_ديسكونيكت": "robotclaw.robot.Robot.disconnect",
    "روبوتكلاو_روبوت_روبوت_سكان": "robotclaw.robot.Robot.scan",
    "روبوتكلاو_روبوت_روبوت_ضبط_جوينت": "robotclaw.robot.Robot.set_joint",
    "روبوتكلاو_روبوت_روبوت_ضبط_جوينتس": "robotclaw.robot.Robot.set_joints",
    "روبوتكلاو_روبوت_روبوت_كونيكت": "robotclaw.robot.Robot.connect",
    "روبوتكلاو_روبوت_روبوت_ونلود_كل": "robotclaw.robot.Robot.unload_all",
    "روبوتكلاو_ريكوردير_بلير_موتيون_بلير": "robotclaw.recorder.player.MotionPlayer",
    "روبوتكلاو_ريكوردير_بلير_موتيون_بلير_إيقاف": "robotclaw.recorder.player.MotionPlayer.stop",
    "روبوتكلاو_ريكوردير_بلير_موتيون_بلير_بلي": "robotclaw.recorder.player.MotionPlayer.play",
    "روبوتكلاو_ريكوردير_بلير_موتيون_بلير_بلي_اسينك": "robotclaw.recorder.player.MotionPlayer.play_async",
    "روبوتكلاو_ريكوردير_بلير_موتيون_بلير_بلي_لوب": "robotclaw.recorder.player.MotionPlayer.play_loop",
    "روبوتكلاو_ريكوردير_ريكوردير_موتيون_ريكوردير": "robotclaw.recorder.recorder.MotionRecorder",
    "روبوتكلاو_ريكوردير_ريكوردير_موتيون_ريكوردير_بدء_ريكوردينج": "robotclaw.recorder.recorder.MotionRecorder.start_recording",
    "روبوتكلاو_ريكوردير_ريكوردير_موتيون_ريكوردير_فينيش_ريكوردينج": "robotclaw.recorder.recorder.MotionRecorder.finish_recording",
    "روبوتكلاو_ريكوردير_ريكوردير_موتيون_ريكوردير_كابتور_فرام": "robotclaw.recorder.recorder.MotionRecorder.capture_frame",
    "روبوتكلاو_ريكوردير_ريكوردير_موتيون_ريكوردير_وندو_آخر_فرام": "robotclaw.recorder.recorder.MotionRecorder.undo_last_frame",
    "روبوتكلاو_ريكوردير_موتيون_بيانات_كيفرام": "robotclaw.recorder.motion_data.Keyframe",
    "روبوتكلاو_ريكوردير_موتيون_بيانات_موتيون_كليب": "robotclaw.recorder.motion_data.MotionClip",
    "روبوتكلاو_ريكوردير_موتيون_بيانات_موتيون_كليب_إلى_قاموس": "robotclaw.recorder.motion_data.MotionClip.to_dict",
    "روبوتكلاو_ريكوردير_موتيون_بيانات_موتيون_كليب_حمّل": "robotclaw.recorder.motion_data.MotionClip.load",
    "روبوتكلاو_ريكوردير_موتيون_بيانات_موتيون_كليب_ساف": "robotclaw.recorder.motion_data.MotionClip.save",
    "روبوتكلاو_ريكوردير_موتيون_بيانات_موتيون_كليب_فروم_قاموس": "robotclaw.recorder.motion_data.MotionClip.from_dict",
    "روبوتكلاو_سيرفو_بوس_سيرفو_بوس": "robotclaw.servo_bus.ServoBus",
    "روبوتكلاو_سيرفو_بوس_سيرفو_بوس_اقرأ_بوسيتيون": "robotclaw.servo_bus.ServoBus.read_position",
    "روبوتكلاو_سيرفو_بوس_سيرفو_بوس_اقرأ_تيمبيراتور": "robotclaw.servo_bus.ServoBus.read_temperature",
    "روبوتكلاو_سيرفو_بوس_سيرفو_بوس_اقرأ_فولتاج": "robotclaw.servo_bus.ServoBus.read_voltage",
    "روبوتكلاو_سيرفو_بوس_سيرفو_بوس_حمّل": "robotclaw.servo_bus.ServoBus.load",
    "روبوتكلاو_سيرفو_بوس_سيرفو_بوس_ديسكونيكت": "robotclaw.servo_bus.ServoBus.disconnect",
    "روبوتكلاو_سيرفو_بوس_سيرفو_بوس_سكان": "robotclaw.servo_bus.ServoBus.scan",
    "روبوتكلاو_سيرفو_بوس_سيرفو_بوس_كونيكت": "robotclaw.servo_bus.ServoBus.connect",
    "روبوتكلاو_سيرفو_بوس_سيرفو_بوس_موف": "robotclaw.servo_bus.ServoBus.move",
    "روبوتكلاو_سيرفو_بوس_سيرفو_بوس_موف_مولتيبل": "robotclaw.servo_bus.ServoBus.move_multiple",
    "روبوتكلاو_سيرفو_بوس_سيرفو_بوس_ونلود": "robotclaw.servo_bus.ServoBus.unload",
    "روبوتكلاو_سيرفو_بوس_سيرفو_ستاتوس": "robotclaw.servo_bus.ServoStatus",
    "روبوتكلاو_كلي_تيتش_مين": "robotclaw.cli.teach_main",
    "روبوتكلاو_كلي_سكان_مين": "robotclaw.cli.scan_main",
    "روبوتكلاو_وبينكلاو_سكيل_افتح_كلاو_سكيل": "robotclaw.openclaw_skill.OpenClawSkill",
    "روبوتكلاو_وبينكلاو_سكيل_افتح_كلاو_سكيل_جلب_سكيل_معلومات": "robotclaw.openclaw_skill.OpenClawSkill.get_skill_info",
    "روبوتكلاو_وبينكلاو_سكيل_افتح_كلاو_سكيل_ديسكونيكت": "robotclaw.openclaw_skill.OpenClawSkill.disconnect",
    "روبوتكلاو_وبينكلاو_سكيل_افتح_كلاو_سكيل_كونيكت": "robotclaw.openclaw_skill.OpenClawSkill.connect",
    "روبوتكلاو_وبينكلاو_سكيل_افتح_كلاو_سكيل_يكسيكوت": "robotclaw.openclaw_skill.OpenClawSkill.execute",
    "روبوتكلاو_وبينكلاو_سكيل_سكيل_نتيجة": "robotclaw.openclaw_skill.SkillResult",
    "روبوتكلاو_وبينكلاو_سكيل_سكيل_نتيجة_إلى_قاموس": "robotclaw.openclaw_skill.SkillResult.to_dict",
}

ROBOTCLAW_CONSTS = {
    "روبوتكلاو_سيرفو_بوس_CMD_ANGLE_LIMIT_READ": "robotclaw.servo_bus.CMD_ANGLE_LIMIT_READ",
    "روبوتكلاو_سيرفو_بوس_CMD_ANGLE_LIMIT_WRITE": "robotclaw.servo_bus.CMD_ANGLE_LIMIT_WRITE",
    "روبوتكلاو_سيرفو_بوس_CMD_ANGLE_وفسيت_READ": "robotclaw.servo_bus.CMD_ANGLE_OFFSET_READ",
    "روبوتكلاو_سيرفو_بوس_CMD_ANGLE_وفسيت_WRITE": "robotclaw.servo_bus.CMD_ANGLE_OFFSET_WRITE",
    "روبوتكلاو_سيرفو_بوس_CMD_ANGLE_وفسيت_ادجوست": "robotclaw.servo_bus.CMD_ANGLE_OFFSET_ADJUST",
    "روبوتكلاو_سيرفو_بوس_CMD_GROUP_MOVE": "robotclaw.servo_bus.CMD_GROUP_MOVE",
    "روبوتكلاو_سيرفو_بوس_CMD_ID_READ": "robotclaw.servo_bus.CMD_ID_READ",
    "روبوتكلاو_سيرفو_بوس_CMD_ID_WRITE": "robotclaw.servo_bus.CMD_ID_WRITE",
    "روبوتكلاو_سيرفو_بوس_CMD_LED_CTRL_READ": "robotclaw.servo_bus.CMD_LED_CTRL_READ",
    "روبوتكلاو_سيرفو_بوس_CMD_LED_CTRL_WRITE": "robotclaw.servo_bus.CMD_LED_CTRL_WRITE",
    "روبوتكلاو_سيرفو_بوس_CMD_LED_ERROR_READ": "robotclaw.servo_bus.CMD_LED_ERROR_READ",
    "روبوتكلاو_سيرفو_بوس_CMD_LED_ERROR_WRITE": "robotclaw.servo_bus.CMD_LED_ERROR_WRITE",
    "روبوتكلاو_سيرفو_بوس_CMD_LOAD_ونلود_READ": "robotclaw.servo_bus.CMD_LOAD_UNLOAD_READ",
    "روبوتكلاو_سيرفو_بوس_CMD_LOAD_ونلود_WRITE": "robotclaw.servo_bus.CMD_LOAD_UNLOAD_WRITE",
    "روبوتكلاو_سيرفو_بوس_CMD_POS_READ": "robotclaw.servo_bus.CMD_POS_READ",
    "روبوتكلاو_سيرفو_بوس_CMD_SERVO_MODE_READ": "robotclaw.servo_bus.CMD_SERVO_MODE_READ",
    "روبوتكلاو_سيرفو_بوس_CMD_SERVO_MODE_WRITE": "robotclaw.servo_bus.CMD_SERVO_MODE_WRITE",
    "روبوتكلاو_سيرفو_بوس_CMD_SERVO_MOVE": "robotclaw.servo_bus.CMD_SERVO_MOVE",
    "روبوتكلاو_سيرفو_بوس_CMD_TEMP_MAX_LIMIT_READ": "robotclaw.servo_bus.CMD_TEMP_MAX_LIMIT_READ",
    "روبوتكلاو_سيرفو_بوس_CMD_TEMP_MAX_LIMIT_WRITE": "robotclaw.servo_bus.CMD_TEMP_MAX_LIMIT_WRITE",
    "روبوتكلاو_سيرفو_بوس_CMD_TEMP_READ": "robotclaw.servo_bus.CMD_TEMP_READ",
    "روبوتكلاو_سيرفو_بوس_CMD_VIN_LIMIT_READ": "robotclaw.servo_bus.CMD_VIN_LIMIT_READ",
    "روبوتكلاو_سيرفو_بوس_CMD_VIN_LIMIT_WRITE": "robotclaw.servo_bus.CMD_VIN_LIMIT_WRITE",
    "روبوتكلاو_سيرفو_بوس_CMD_VIN_READ": "robotclaw.servo_bus.CMD_VIN_READ",
    "روبوتكلاو_سيرفو_بوس_FRAME_هيدير": "robotclaw.servo_bus.FRAME_HEADER",
    "روبوتكلاو_سيرفو_بوس_افتراضي_باودرات": "robotclaw.servo_bus.DEFAULT_BAUDRATE",
    "روبوتكلاو_سيرفو_بوس_افتراضي_مهلة": "robotclaw.servo_bus.DEFAULT_TIMEOUT",
    "روبوتكلاو_سيرفو_بوس_برودكاست_ID": "robotclaw.servo_bus.BROADCAST_ID",
}

IMPORT_MODULES = ['robotclaw', 'robotclaw.cli', 'robotclaw.openclaw_skill', 'robotclaw.recorder.motion_data', 'robotclaw.recorder.player', 'robotclaw.recorder.recorder', 'robotclaw.robot', 'robotclaw.robot_config', 'robotclaw.servo_bus']
IMPORT_CHECK = r"(?<![\w.])(?:robotclaw)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBOTCLAW_HELP = [
    "# robotclaw - مكتبة robotclaw للغة APL",
]

_ROBOTCLAW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robotclaw_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBOTCLAW_CONSTS:
        return ROBOTCLAW_CONSTS[word]
    if word in ROBOTCLAW_FUNCS:
        return ROBOTCLAW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBOTCLAW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBOTCLAW_TOKEN.sub(_robotclaw_replace, text)
