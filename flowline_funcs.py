"""مولّد تلقائياً — مكتبة flowline لـ APL.

مكتبة flowline للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flowline، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLOWLINE_FUNCS = {
    "مكتبة_إعداد_أساس_إعداد": "flowline.config.BaseConfig",
    "مكتبة_إعداد_برود_إعداد": "flowline.config.ProdConfig",
    "مكتبة_إعداد_ديف_إعداد": "flowline.config.DevConfig",
    "مكتبة_ابي_راوتيس_إنشاء_تاسك": "flowline.api.routes.create_task",
    "مكتبة_ابي_راوتيس_تيست_بريبار": "flowline.api.routes_test.prepare",
    "مكتبة_ابي_راوتيس_تيست_جلب_اب": "flowline.api.routes_test.get_app",
    "مكتبة_ابي_راوتيس_تيست_جلب_بروسيسيس": "flowline.api.routes_test.get_processes",
    "مكتبة_ابي_راوتيس_تيست_جلب_جبو_تاسكس": "flowline.api.routes_test.get_gpu_tasks",
    "مكتبة_ابي_راوتيس_تيست_جلب_جبوس": "flowline.api.routes_test.get_gpus",
    "مكتبة_ابي_راوتيس_تيست_جلب_كوماند": "flowline.api.routes_test.get_command",
    "مكتبة_ابي_راوتيس_جلب_اب": "flowline.api.routes.get_app",
    "مكتبة_ابي_راوتيس_جلب_بروسيسيس": "flowline.api.routes.get_processes",
    "مكتبة_ابي_راوتيس_جلب_تاسك_قائمة": "flowline.api.routes.get_task_list",
    "مكتبة_ابي_راوتيس_جلب_جبو_تاسكس": "flowline.api.routes.get_gpu_tasks",
    "مكتبة_ابي_راوتيس_جلب_جبوس": "flowline.api.routes.get_gpus",
    "مكتبة_ابي_راوتيس_جلب_سجل_كونتينت": "flowline.api.routes.get_log_content",
    "مكتبة_ابي_راوتيس_جلب_سيستيم_معلومات": "flowline.api.routes.get_system_info",
    "مكتبة_ابي_راوتيس_جلب_وبتيم": "flowline.api.routes.get_uptime",
    "مكتبة_ابي_راوتيس_سجل_أسطر": "flowline.api.routes.log_lines",
    "مكتبة_ابي_راوتيس_سجل_ملف_قائمة": "flowline.api.routes.log_file_list",
    "مكتبة_ابي_راوتيس_سويتش_جبو": "flowline.api.routes.switch_gpu",
    "مكتبة_ابي_راوتيس_شغّل_بروسيس_لوب": "flowline.api.routes.run_process_loop",
    "مكتبة_ابي_راوتيس_كيل_بروسيس": "flowline.api.routes.kill_process",
    "مكتبة_ابي_ينتيرفاك_شغّل_كلي": "flowline.api.interface.run_cli",
    "مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك": "flowline.api.interface.CommandLineInterface",
    "مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_EOF": "flowline.api.interface.CommandLineInterface.do_EOF",
    "مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_أدنى": "flowline.api.interface.CommandLineInterface.do_min",
    "مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_أقصى": "flowline.api.interface.CommandLineInterface.do_max",
    "مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_تاسك": "flowline.api.interface.CommandLineInterface.do_task",
    "مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_جبو": "flowline.api.interface.CommandLineInterface.do_gpu",
    "مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_جبوس": "flowline.api.interface.CommandLineInterface.do_gpus",
    "مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_شغّل": "flowline.api.interface.CommandLineInterface.do_run",
    "مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_كيل": "flowline.api.interface.CommandLineInterface.do_kill",
    "مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_كيلجبو": "flowline.api.interface.CommandLineInterface.do_killgpu",
    "مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_لس": "flowline.api.interface.CommandLineInterface.do_ls",
    "مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_يكسيت": "flowline.api.interface.CommandLineInterface.do_exit",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير": "flowline.core.program.ProgramManager",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_إنشاء_تاسك": "flowline.core.program.ProgramManager.create_task",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_بدء_بروسيس_لوب": "flowline.core.program.ProgramManager.start_process_loop",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_جديد_بروسيس": "flowline.core.program.ProgramManager.new_process",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_جلب_أدنى_بروسيس_ميموري": "flowline.core.program.ProgramManager.get_min_process_memory",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_جلب_أقصى_بروسيسيس": "flowline.core.program.ProgramManager.get_max_processes",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_جلب_بروسيس_قاموس": "flowline.core.program.ProgramManager.get_process_dict",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_جلب_بروسيس_قاموس_حسب_جبو": "flowline.core.program.ProgramManager.get_process_dict_by_gpu",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_جلب_تاسك_قاموس": "flowline.core.program.ProgramManager.get_task_dict",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_جلب_جبو_قاموس": "flowline.core.program.ProgramManager.get_gpu_dict",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_سويتش_جبو": "flowline.core.program.ProgramManager.switch_gpu",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_سويتش_شغّل": "flowline.core.program.ProgramManager.switch_run",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_سينتشرونيزيد": "flowline.core.program.ProgramManager.synchronized",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_شغّل_لوب": "flowline.core.program.ProgramManager.run_loop",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_ضبط_أدنى_بروسيس_ميموري": "flowline.core.program.ProgramManager.set_min_process_memory",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_ضبط_أقصى_بروسيسيس": "flowline.core.program.ProgramManager.set_max_processes",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_عند_بروسيس_تشانجيد": "flowline.core.program.ProgramManager.on_process_changed",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_عند_جبو_فلاش": "flowline.core.program.ProgramManager.on_gpu_flash",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_كيل_بروسيس": "flowline.core.program.ProgramManager.kill_process",
    "مكتبة_كور_بروجرام_بروجرام_ماناجير_كيل_بروسيس_حسب_جبو": "flowline.core.program.ProgramManager.kill_process_by_gpu",
    "مكتبة_كور_بروسيس_بروسيس": "flowline.core.process.Process",
    "مكتبة_كور_بروسيس_بروسيس_تشانج_ستاتوس": "flowline.core.process.Process.change_status",
    "مكتبة_كور_بروسيس_بروسيس_جلب_ستاتوس": "flowline.core.process.Process.get_status",
    "مكتبة_كور_بروسيس_بروسيس_جلب_قاموس": "flowline.core.process.Process.get_dict",
    "مكتبة_كور_بروسيس_بروسيس_ستاتوس": "flowline.core.process.ProcessStatus",
    "مكتبة_كور_بروسيس_بروسيس_شغّل": "flowline.core.process.Process.run",
    "مكتبة_كور_بروسيس_بروسيس_عند_فيليد": "flowline.core.process.Process.on_failed",
    "مكتبة_كور_بروسيس_بروسيس_عند_كومبليتيد": "flowline.core.process.Process.on_completed",
    "مكتبة_كور_بروسيس_بروسيس_كيل": "flowline.core.process.Process.kill",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير": "flowline.core.process.ProcessManager",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير_أضف_بروسيس": "flowline.core.process.ProcessManager.add_process",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير_احذف_بروسيس": "flowline.core.process.ProcessManager.remove_process",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير_جلب_أقصى_بروسيسيس": "flowline.core.process.ProcessManager.get_max_processes",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير_جلب_بروسيس_قاموس": "flowline.core.process.ProcessManager.get_process_dict",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير_جلب_بروسيس_قاموس_حسب_جبو": "flowline.core.process.ProcessManager.get_process_dict_by_gpu",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير_سينتشرونيزيد": "flowline.core.process.ProcessManager.synchronized",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير_ضبط_أقصى_بروسيسيس": "flowline.core.process.ProcessManager.set_max_processes",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير_عند_بروسيس_حالة": "flowline.core.process.ProcessManager.on_process_state",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير_كيل_بروسيس_حسب_جبو": "flowline.core.process.ProcessManager.kill_process_by_gpu",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير_كيل_بروسيس_حسب_يد": "flowline.core.process.ProcessManager.kill_process_by_id",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير_كيل_كل_بروسيسيس": "flowline.core.process.ProcessManager.kill_all_processes",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير_هاف_سباك": "flowline.core.process.ProcessManager.have_space",
    "مكتبة_كور_بروسيس_بروسيس_ماناجير_يد_جينيراتور": "flowline.core.process.ProcessManager.id_generator",
    "مكتبة_كور_تاسك_تاسك": "flowline.core.task.Task",
    "مكتبة_كور_تاسك_تاسك_جلب_قاموس": "flowline.core.task.Task.get_dict",
    "مكتبة_كور_تاسك_تاسك_ستاتوس": "flowline.core.task.TaskStatus",
    "مكتبة_كور_تاسك_تاسك_ماناجير": "flowline.core.task.TaskManager",
    "مكتبة_كور_تاسك_تاسك_ماناجير_إنشاء_تاسك": "flowline.core.task.TaskManager.create_task",
    "مكتبة_كور_تاسك_تاسك_ماناجير_بوت_تاسك_يدس": "flowline.core.task.TaskManager.put_task_ids",
    "مكتبة_كور_تاسك_تاسك_ماناجير_جلب_التالي_تاسك": "flowline.core.task.TaskManager.get_next_task",
    "مكتبة_كور_تاسك_تاسك_ماناجير_جلب_تاسك_قاموس": "flowline.core.task.TaskManager.get_task_dict",
    "مكتبة_كور_تاسك_تاسك_ماناجير_حدّث_تاسك_يدس": "flowline.core.task.TaskManager.update_task_ids",
    "مكتبة_كور_تاسك_تاسك_ماناجير_سينتشرونيزيد": "flowline.core.task.TaskManager.synchronized",
    "مكتبة_كور_تاسك_تاسك_ماناجير_فورمات_تيدي_دف": "flowline.core.task.TaskManager.format_tidy_df",
    "مكتبة_كور_جبو_GPU": "flowline.core.gpu.GPU",
    "مكتبة_كور_جبو_GPU_جلب_قاموس": "flowline.core.gpu.GPU.get_dict",
    "مكتبة_كور_جبو_GPU_فلاش": "flowline.core.gpu.GPU.flash",
    "مكتبة_كور_جبو_GPU_ماناجير": "flowline.core.gpu.GPU_Manager",
    "مكتبة_كور_جبو_GPU_ماناجير_تشوس_جبو": "flowline.core.gpu.GPU_Manager.choose_gpu",
    "مكتبة_كور_جبو_GPU_ماناجير_جلب_أدنى_بروسيس_ميموري": "flowline.core.gpu.GPU_Manager.get_min_process_memory",
    "مكتبة_كور_جبو_GPU_ماناجير_جلب_جبو_قاموس": "flowline.core.gpu.GPU_Manager.get_gpu_dict",
    "مكتبة_كور_جبو_GPU_ماناجير_حدّث_وسير_بروسيس_نوم": "flowline.core.gpu.GPU_Manager.update_user_process_num",
    "مكتبة_كور_جبو_GPU_ماناجير_سويتش_جبو": "flowline.core.gpu.GPU_Manager.switch_gpu",
    "مكتبة_كور_جبو_GPU_ماناجير_سينتشرونيزيد": "flowline.core.gpu.GPU_Manager.synchronized",
    "مكتبة_كور_جبو_GPU_ماناجير_ضبط_أدنى_بروسيس_ميموري": "flowline.core.gpu.GPU_Manager.set_min_process_memory",
    "مكتبة_كور_جبو_GPU_ماناجير_فلاش_كل_جبو": "flowline.core.gpu.GPU_Manager.flash_all_gpu",
    "مكتبة_كور_جبو_GPU_معلومات": "flowline.core.gpu.GPU_info",
    "مكتبة_كور_جبو_GPU_معلومات_إلى_قاموس": "flowline.core.gpu.GPU_info.to_dict",
    "مكتبة_كور_جبو_جلب_جبو_عدد": "flowline.core.gpu.get_gpu_count",
    "مكتبة_وتيلس_بوبين_بروسيس": "flowline.utils.PopenProcess",
    "مكتبة_وتيلس_بوبين_بروسيس_فكب": "flowline.utils.PopenProcess.fcb",
    "مكتبة_وتيلس_سجل_سجل": "flowline.utils.log.Log",
    "مكتبة_وتيلس_سجل_سجل_خطأ": "flowline.utils.log.Log.error",
    "مكتبة_وتيلس_سجل_سجل_ديبوج": "flowline.utils.log.Log.debug",
    "مكتبة_وتيلس_سجل_سجل_معلومات": "flowline.utils.log.Log.info",
    "مكتبة_وتيلس_سجل_سجل_وارنينج": "flowline.utils.log.Log.warning",
}

FLOWLINE_CONSTS = {
    "مكتبة_إعداد_أساس_إعداد_DEBUG": "flowline.config.BaseConfig.DEBUG",
    "مكتبة_إعداد_أساس_إعداد_افتراضي_LOOP_SLEEP_TIME": "flowline.config.BaseConfig.DEFAULT_LOOP_SLEEP_TIME",
    "مكتبة_إعداد_أساس_إعداد_افتراضي_MAX_بروسيسيس": "flowline.config.BaseConfig.DEFAULT_MAX_PROCESSES",
    "مكتبة_إعداد_أساس_إعداد_افتراضي_MIN_بروسيس_ميموري": "flowline.config.BaseConfig.DEFAULT_MIN_PROCESS_MEMORY",
    "مكتبة_إعداد_برود_إعداد_DEBUG": "flowline.config.ProdConfig.DEBUG",
    "مكتبة_إعداد_ديف_إعداد_DEBUG": "flowline.config.DevConfig.DEBUG",
    "مكتبة_كور_بروسيس_بروسيس_ستاتوس_بيندينج": "flowline.core.process.ProcessStatus.PENDING",
    "مكتبة_كور_بروسيس_بروسيس_ستاتوس_رونينج": "flowline.core.process.ProcessStatus.RUNNING",
    "مكتبة_كور_بروسيس_بروسيس_ستاتوس_فيليد": "flowline.core.process.ProcessStatus.FAILED",
    "مكتبة_كور_بروسيس_بروسيس_ستاتوس_كومبليتيد": "flowline.core.process.ProcessStatus.COMPLETED",
    "مكتبة_كور_بروسيس_بروسيس_ستاتوس_كيليد": "flowline.core.process.ProcessStatus.KILLED",
    "مكتبة_كور_بروسيس_بروسيس_ستاتوس_كيلينج": "flowline.core.process.ProcessStatus.KILLING",
    "مكتبة_كور_تاسك_تاسك_ستاتوس_بيندينج": "flowline.core.task.TaskStatus.PENDING",
    "مكتبة_كور_تاسك_تاسك_ستاتوس_رونينج": "flowline.core.task.TaskStatus.RUNNING",
    "مكتبة_كور_تاسك_تاسك_ستاتوس_كومبليتيد": "flowline.core.task.TaskStatus.COMPLETED",
}

IMPORT_MODULES = ['flowline', 'flowline.api.interface', 'flowline.api.routes', 'flowline.api.routes_test', 'flowline.config', 'flowline.core.gpu', 'flowline.core.process', 'flowline.core.program', 'flowline.core.task', 'flowline.utils', 'flowline.utils.log']
IMPORT_CHECK = r"(?<![\w.])(?:flowline)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLOWLINE_HELP = [
    "# flowline - مكتبة flowline للغة APL",
]

_FLOWLINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flowline_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLOWLINE_CONSTS:
        return FLOWLINE_CONSTS[word]
    if word in FLOWLINE_FUNCS:
        return FLOWLINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLOWLINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLOWLINE_TOKEN.sub(_flowline_replace, text)
