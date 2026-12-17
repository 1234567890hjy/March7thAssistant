"""触屏 720p 差分宇宙单任务入口。

放到 fork 仓库的 tasks/touch/divergent_universe.py。

设计要点：
- 不重写差分宇宙流程，直接复用电脑版 DivergentUniverse。
- 坐标由 auto 层按 ui_profile=touch_720 自动从 1920x1080 缩放到 1280x720。
- 图片路径由 UIProfile.resolve_image_path 自动映射到 assets/touch_720/images/。
- 手机端 FIXED_SETTINGS 里 notification_enable=False，start() 内通知自动降级为日志。
- universe_type（normal/cycle）与等级等由 cfg 读取，Kotlin 端设置里传入。
"""
from tasks.weekly.divergent_universe import DivergentUniverse


def run_standalone():
    """单任务入口：被 android_task.py 的 TASK_TARGETS['DIVERGENT'] 调用。"""
    return DivergentUniverse().start()


def run_resume():
    """中途接管：玩家已手动开局的差分宇宙，只跑完当前这一轮。"""
    return DivergentUniverse().start(resume=True)
