# مكتبة robotclaw للغة APL

مكتبة robotclaw للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `robotclaw`.

## التثبيت

```
عمار مكتبة تحميل robotclaw
```

أو من داخل مشروعك:

```apl
استورد robotclaw
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `robotclaw`، فلازم تكون متسطبة:

```
pip install robotclaw
```

## الكلمات اللي بتضيفها

**86 عنصراً عربياً** (الدوال: 58، الثوابت: 28).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `روبوتكلاو_روبوت_إعداد_جوينت_إعداد` | `robotclaw.robot_config.JointConfig` | دالة |
| `روبوتكلاو_روبوت_إعداد_جوينت_إعداد_ابلي_ديريكتيون` | `robotclaw.robot_config.JointConfig.apply_direction` | دالة |
| `روبوتكلاو_روبوت_إعداد_جوينت_إعداد_ونابلي_ديريكتيون` | `robotclaw.robot_config.JointConfig.unapply_direction` | دالة |
| `روبوتكلاو_روبوت_إعداد_روبوت_إعداد` | `robotclaw.robot_config.RobotConfig` | دالة |
| `روبوتكلاو_روبوت_إعداد_روبوت_إعداد_إلى_قاموس` | `robotclaw.robot_config.RobotConfig.to_dict` | دالة |
| `روبوتكلاو_روبوت_إعداد_روبوت_إعداد_جلب_جوينت` | `robotclaw.robot_config.RobotConfig.get_joint` | دالة |
| `روبوتكلاو_روبوت_إعداد_روبوت_إعداد_حمّل` | `robotclaw.robot_config.RobotConfig.load` | دالة |
| `روبوتكلاو_روبوت_إعداد_روبوت_إعداد_ساف` | `robotclaw.robot_config.RobotConfig.save` | دالة |
| `روبوتكلاو_روبوت_إعداد_روبوت_إعداد_فروم_قاموس` | `robotclaw.robot_config.RobotConfig.from_dict` | دالة |
| `روبوتكلاو_روبوت_إعداد_ليج_إعداد` | `robotclaw.robot_config.LegConfig` | دالة |
| `روبوتكلاو_روبوت_إعداد_ليج_إعداد_جلب_جوينت` | `robotclaw.robot_config.LegConfig.get_joint` | دالة |
| `روبوتكلاو_روبوت_روبوت` | `robotclaw.robot.Robot` | دالة |
| `روبوتكلاو_روبوت_روبوت_جلب_بوسيتيونس` | `robotclaw.robot.Robot.get_positions` | دالة |
| `روبوتكلاو_روبوت_روبوت_جو_هوم` | `robotclaw.robot.Robot.go_home` | دالة |
| `روبوتكلاو_روبوت_روبوت_حمّل_كل` | `robotclaw.robot.Robot.load_all` | دالة |
| `روبوتكلاو_روبوت_روبوت_ديسكونيكت` | `robotclaw.robot.Robot.disconnect` | دالة |
| `روبوتكلاو_روبوت_روبوت_سكان` | `robotclaw.robot.Robot.scan` | دالة |
| `روبوتكلاو_روبوت_روبوت_ضبط_جوينت` | `robotclaw.robot.Robot.set_joint` | دالة |
| `روبوتكلاو_روبوت_روبوت_ضبط_جوينتس` | `robotclaw.robot.Robot.set_joints` | دالة |
| `روبوتكلاو_روبوت_روبوت_كونيكت` | `robotclaw.robot.Robot.connect` | دالة |
| `روبوتكلاو_روبوت_روبوت_ونلود_كل` | `robotclaw.robot.Robot.unload_all` | دالة |
| `روبوتكلاو_ريكوردير_بلير_موتيون_بلير` | `robotclaw.recorder.player.MotionPlayer` | دالة |
| `روبوتكلاو_ريكوردير_بلير_موتيون_بلير_إيقاف` | `robotclaw.recorder.player.MotionPlayer.stop` | دالة |
| `روبوتكلاو_ريكوردير_بلير_موتيون_بلير_بلي` | `robotclaw.recorder.player.MotionPlayer.play` | دالة |
| `روبوتكلاو_ريكوردير_بلير_موتيون_بلير_بلي_اسينك` | `robotclaw.recorder.player.MotionPlayer.play_async` | دالة |
| `روبوتكلاو_ريكوردير_بلير_موتيون_بلير_بلي_لوب` | `robotclaw.recorder.player.MotionPlayer.play_loop` | دالة |
| `روبوتكلاو_ريكوردير_ريكوردير_موتيون_ريكوردير` | `robotclaw.recorder.recorder.MotionRecorder` | دالة |
| `روبوتكلاو_ريكوردير_ريكوردير_موتيون_ريكوردير_بدء_ريكوردينج` | `robotclaw.recorder.recorder.MotionRecorder.start_recording` | دالة |
| `روبوتكلاو_ريكوردير_ريكوردير_موتيون_ريكوردير_فينيش_ريكوردينج` | `robotclaw.recorder.recorder.MotionRecorder.finish_recording` | دالة |
| `روبوتكلاو_ريكوردير_ريكوردير_موتيون_ريكوردير_كابتور_فرام` | `robotclaw.recorder.recorder.MotionRecorder.capture_frame` | دالة |
| `روبوتكلاو_ريكوردير_ريكوردير_موتيون_ريكوردير_وندو_آخر_فرام` | `robotclaw.recorder.recorder.MotionRecorder.undo_last_frame` | دالة |
| `روبوتكلاو_ريكوردير_موتيون_بيانات_كيفرام` | `robotclaw.recorder.motion_data.Keyframe` | دالة |
| `روبوتكلاو_ريكوردير_موتيون_بيانات_موتيون_كليب` | `robotclaw.recorder.motion_data.MotionClip` | دالة |
| `روبوتكلاو_ريكوردير_موتيون_بيانات_موتيون_كليب_إلى_قاموس` | `robotclaw.recorder.motion_data.MotionClip.to_dict` | دالة |
| `روبوتكلاو_ريكوردير_موتيون_بيانات_موتيون_كليب_حمّل` | `robotclaw.recorder.motion_data.MotionClip.load` | دالة |
| `روبوتكلاو_ريكوردير_موتيون_بيانات_موتيون_كليب_ساف` | `robotclaw.recorder.motion_data.MotionClip.save` | دالة |
| `روبوتكلاو_ريكوردير_موتيون_بيانات_موتيون_كليب_فروم_قاموس` | `robotclaw.recorder.motion_data.MotionClip.from_dict` | دالة |
| `روبوتكلاو_سيرفو_بوس_سيرفو_بوس` | `robotclaw.servo_bus.ServoBus` | دالة |
| `روبوتكلاو_سيرفو_بوس_سيرفو_بوس_اقرأ_بوسيتيون` | `robotclaw.servo_bus.ServoBus.read_position` | دالة |
| `روبوتكلاو_سيرفو_بوس_سيرفو_بوس_اقرأ_تيمبيراتور` | `robotclaw.servo_bus.ServoBus.read_temperature` | دالة |
| `روبوتكلاو_سيرفو_بوس_سيرفو_بوس_اقرأ_فولتاج` | `robotclaw.servo_bus.ServoBus.read_voltage` | دالة |
| `روبوتكلاو_سيرفو_بوس_سيرفو_بوس_حمّل` | `robotclaw.servo_bus.ServoBus.load` | دالة |
| `روبوتكلاو_سيرفو_بوس_سيرفو_بوس_ديسكونيكت` | `robotclaw.servo_bus.ServoBus.disconnect` | دالة |
| `روبوتكلاو_سيرفو_بوس_سيرفو_بوس_سكان` | `robotclaw.servo_bus.ServoBus.scan` | دالة |
| `روبوتكلاو_سيرفو_بوس_سيرفو_بوس_كونيكت` | `robotclaw.servo_bus.ServoBus.connect` | دالة |
| `روبوتكلاو_سيرفو_بوس_سيرفو_بوس_موف` | `robotclaw.servo_bus.ServoBus.move` | دالة |
| `روبوتكلاو_سيرفو_بوس_سيرفو_بوس_موف_مولتيبل` | `robotclaw.servo_bus.ServoBus.move_multiple` | دالة |
| `روبوتكلاو_سيرفو_بوس_سيرفو_بوس_ونلود` | `robotclaw.servo_bus.ServoBus.unload` | دالة |
| `روبوتكلاو_سيرفو_بوس_سيرفو_ستاتوس` | `robotclaw.servo_bus.ServoStatus` | دالة |
| `روبوتكلاو_كلي_تيتش_مين` | `robotclaw.cli.teach_main` | دالة |
| `روبوتكلاو_كلي_سكان_مين` | `robotclaw.cli.scan_main` | دالة |
| `روبوتكلاو_وبينكلاو_سكيل_افتح_كلاو_سكيل` | `robotclaw.openclaw_skill.OpenClawSkill` | دالة |
| `روبوتكلاو_وبينكلاو_سكيل_افتح_كلاو_سكيل_جلب_سكيل_معلومات` | `robotclaw.openclaw_skill.OpenClawSkill.get_skill_info` | دالة |
| `روبوتكلاو_وبينكلاو_سكيل_افتح_كلاو_سكيل_ديسكونيكت` | `robotclaw.openclaw_skill.OpenClawSkill.disconnect` | دالة |
| `روبوتكلاو_وبينكلاو_سكيل_افتح_كلاو_سكيل_كونيكت` | `robotclaw.openclaw_skill.OpenClawSkill.connect` | دالة |
| `روبوتكلاو_وبينكلاو_سكيل_افتح_كلاو_سكيل_يكسيكوت` | `robotclaw.openclaw_skill.OpenClawSkill.execute` | دالة |
| `روبوتكلاو_وبينكلاو_سكيل_سكيل_نتيجة` | `robotclaw.openclaw_skill.SkillResult` | دالة |
| `روبوتكلاو_وبينكلاو_سكيل_سكيل_نتيجة_إلى_قاموس` | `robotclaw.openclaw_skill.SkillResult.to_dict` | دالة |
| `روبوتكلاو_سيرفو_بوس_CMD_ANGLE_LIMIT_READ` | `robotclaw.servo_bus.CMD_ANGLE_LIMIT_READ` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_ANGLE_LIMIT_WRITE` | `robotclaw.servo_bus.CMD_ANGLE_LIMIT_WRITE` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_ANGLE_وفسيت_READ` | `robotclaw.servo_bus.CMD_ANGLE_OFFSET_READ` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_ANGLE_وفسيت_WRITE` | `robotclaw.servo_bus.CMD_ANGLE_OFFSET_WRITE` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_ANGLE_وفسيت_ادجوست` | `robotclaw.servo_bus.CMD_ANGLE_OFFSET_ADJUST` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_GROUP_MOVE` | `robotclaw.servo_bus.CMD_GROUP_MOVE` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_ID_READ` | `robotclaw.servo_bus.CMD_ID_READ` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_ID_WRITE` | `robotclaw.servo_bus.CMD_ID_WRITE` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_LED_CTRL_READ` | `robotclaw.servo_bus.CMD_LED_CTRL_READ` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_LED_CTRL_WRITE` | `robotclaw.servo_bus.CMD_LED_CTRL_WRITE` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_LED_ERROR_READ` | `robotclaw.servo_bus.CMD_LED_ERROR_READ` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_LED_ERROR_WRITE` | `robotclaw.servo_bus.CMD_LED_ERROR_WRITE` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_LOAD_ونلود_READ` | `robotclaw.servo_bus.CMD_LOAD_UNLOAD_READ` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_LOAD_ونلود_WRITE` | `robotclaw.servo_bus.CMD_LOAD_UNLOAD_WRITE` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_POS_READ` | `robotclaw.servo_bus.CMD_POS_READ` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_SERVO_MODE_READ` | `robotclaw.servo_bus.CMD_SERVO_MODE_READ` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_SERVO_MODE_WRITE` | `robotclaw.servo_bus.CMD_SERVO_MODE_WRITE` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_SERVO_MOVE` | `robotclaw.servo_bus.CMD_SERVO_MOVE` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_TEMP_MAX_LIMIT_READ` | `robotclaw.servo_bus.CMD_TEMP_MAX_LIMIT_READ` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_TEMP_MAX_LIMIT_WRITE` | `robotclaw.servo_bus.CMD_TEMP_MAX_LIMIT_WRITE` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_TEMP_READ` | `robotclaw.servo_bus.CMD_TEMP_READ` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_VIN_LIMIT_READ` | `robotclaw.servo_bus.CMD_VIN_LIMIT_READ` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_VIN_LIMIT_WRITE` | `robotclaw.servo_bus.CMD_VIN_LIMIT_WRITE` | ثابت |
| `روبوتكلاو_سيرفو_بوس_CMD_VIN_READ` | `robotclaw.servo_bus.CMD_VIN_READ` | ثابت |
| `روبوتكلاو_سيرفو_بوس_FRAME_هيدير` | `robotclaw.servo_bus.FRAME_HEADER` | ثابت |
| `روبوتكلاو_سيرفو_بوس_افتراضي_باودرات` | `robotclaw.servo_bus.DEFAULT_BAUDRATE` | ثابت |
| `روبوتكلاو_سيرفو_بوس_افتراضي_مهلة` | `robotclaw.servo_bus.DEFAULT_TIMEOUT` | ثابت |
| `روبوتكلاو_سيرفو_بوس_برودكاست_ID` | `robotclaw.servo_bus.BROADCAST_ID` | ثابت |
