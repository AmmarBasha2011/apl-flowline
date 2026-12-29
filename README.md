Last updated: 2026-12-28

# مكتبة flowline للغة APL

مكتبة flowline للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flowline`.

## التثبيت

```
عمار مكتبة تحميل flowline
```

أو من داخل مشروعك:

```apl
استورد flowline
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flowline`، فلازم تكون متسطبة:

```
pip install fline
```

## الكلمات اللي بتضيفها

**127 عنصراً عربياً** (الدوال: 112، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_إعداد_أساس_إعداد` | `flowline.config.BaseConfig` | دالة |
| `مكتبة_إعداد_برود_إعداد` | `flowline.config.ProdConfig` | دالة |
| `مكتبة_إعداد_ديف_إعداد` | `flowline.config.DevConfig` | دالة |
| `مكتبة_ابي_راوتيس_إنشاء_تاسك` | `flowline.api.routes.create_task` | دالة |
| `مكتبة_ابي_راوتيس_تيست_بريبار` | `flowline.api.routes_test.prepare` | دالة |
| `مكتبة_ابي_راوتيس_تيست_جلب_اب` | `flowline.api.routes_test.get_app` | دالة |
| `مكتبة_ابي_راوتيس_تيست_جلب_بروسيسيس` | `flowline.api.routes_test.get_processes` | دالة |
| `مكتبة_ابي_راوتيس_تيست_جلب_جبو_تاسكس` | `flowline.api.routes_test.get_gpu_tasks` | دالة |
| `مكتبة_ابي_راوتيس_تيست_جلب_جبوس` | `flowline.api.routes_test.get_gpus` | دالة |
| `مكتبة_ابي_راوتيس_تيست_جلب_كوماند` | `flowline.api.routes_test.get_command` | دالة |
| `مكتبة_ابي_راوتيس_جلب_اب` | `flowline.api.routes.get_app` | دالة |
| `مكتبة_ابي_راوتيس_جلب_بروسيسيس` | `flowline.api.routes.get_processes` | دالة |
| `مكتبة_ابي_راوتيس_جلب_تاسك_قائمة` | `flowline.api.routes.get_task_list` | دالة |
| `مكتبة_ابي_راوتيس_جلب_جبو_تاسكس` | `flowline.api.routes.get_gpu_tasks` | دالة |
| `مكتبة_ابي_راوتيس_جلب_جبوس` | `flowline.api.routes.get_gpus` | دالة |
| `مكتبة_ابي_راوتيس_جلب_سجل_كونتينت` | `flowline.api.routes.get_log_content` | دالة |
| `مكتبة_ابي_راوتيس_جلب_سيستيم_معلومات` | `flowline.api.routes.get_system_info` | دالة |
| `مكتبة_ابي_راوتيس_جلب_وبتيم` | `flowline.api.routes.get_uptime` | دالة |
| `مكتبة_ابي_راوتيس_سجل_أسطر` | `flowline.api.routes.log_lines` | دالة |
| `مكتبة_ابي_راوتيس_سجل_ملف_قائمة` | `flowline.api.routes.log_file_list` | دالة |
| `مكتبة_ابي_راوتيس_سويتش_جبو` | `flowline.api.routes.switch_gpu` | دالة |
| `مكتبة_ابي_راوتيس_شغّل_بروسيس_لوب` | `flowline.api.routes.run_process_loop` | دالة |
| `مكتبة_ابي_راوتيس_كيل_بروسيس` | `flowline.api.routes.kill_process` | دالة |
| `مكتبة_ابي_ينتيرفاك_شغّل_كلي` | `flowline.api.interface.run_cli` | دالة |
| `مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك` | `flowline.api.interface.CommandLineInterface` | دالة |
| `مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_EOF` | `flowline.api.interface.CommandLineInterface.do_EOF` | دالة |
| `مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_أدنى` | `flowline.api.interface.CommandLineInterface.do_min` | دالة |
| `مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_أقصى` | `flowline.api.interface.CommandLineInterface.do_max` | دالة |
| `مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_تاسك` | `flowline.api.interface.CommandLineInterface.do_task` | دالة |
| `مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_جبو` | `flowline.api.interface.CommandLineInterface.do_gpu` | دالة |
| `مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_جبوس` | `flowline.api.interface.CommandLineInterface.do_gpus` | دالة |
| `مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_شغّل` | `flowline.api.interface.CommandLineInterface.do_run` | دالة |
| `مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_كيل` | `flowline.api.interface.CommandLineInterface.do_kill` | دالة |
| `مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_كيلجبو` | `flowline.api.interface.CommandLineInterface.do_killgpu` | دالة |
| `مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_لس` | `flowline.api.interface.CommandLineInterface.do_ls` | دالة |
| `مكتبة_ابي_ينتيرفاك_كوماند_سطر_ينتيرفاك_دو_يكسيت` | `flowline.api.interface.CommandLineInterface.do_exit` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير` | `flowline.core.program.ProgramManager` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_إنشاء_تاسك` | `flowline.core.program.ProgramManager.create_task` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_بدء_بروسيس_لوب` | `flowline.core.program.ProgramManager.start_process_loop` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_جديد_بروسيس` | `flowline.core.program.ProgramManager.new_process` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_جلب_أدنى_بروسيس_ميموري` | `flowline.core.program.ProgramManager.get_min_process_memory` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_جلب_أقصى_بروسيسيس` | `flowline.core.program.ProgramManager.get_max_processes` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_جلب_بروسيس_قاموس` | `flowline.core.program.ProgramManager.get_process_dict` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_جلب_بروسيس_قاموس_حسب_جبو` | `flowline.core.program.ProgramManager.get_process_dict_by_gpu` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_جلب_تاسك_قاموس` | `flowline.core.program.ProgramManager.get_task_dict` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_جلب_جبو_قاموس` | `flowline.core.program.ProgramManager.get_gpu_dict` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_سويتش_جبو` | `flowline.core.program.ProgramManager.switch_gpu` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_سويتش_شغّل` | `flowline.core.program.ProgramManager.switch_run` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_سينتشرونيزيد` | `flowline.core.program.ProgramManager.synchronized` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_شغّل_لوب` | `flowline.core.program.ProgramManager.run_loop` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_ضبط_أدنى_بروسيس_ميموري` | `flowline.core.program.ProgramManager.set_min_process_memory` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_ضبط_أقصى_بروسيسيس` | `flowline.core.program.ProgramManager.set_max_processes` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_عند_بروسيس_تشانجيد` | `flowline.core.program.ProgramManager.on_process_changed` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_عند_جبو_فلاش` | `flowline.core.program.ProgramManager.on_gpu_flash` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_كيل_بروسيس` | `flowline.core.program.ProgramManager.kill_process` | دالة |
| `مكتبة_كور_بروجرام_بروجرام_ماناجير_كيل_بروسيس_حسب_جبو` | `flowline.core.program.ProgramManager.kill_process_by_gpu` | دالة |
| `مكتبة_كور_بروسيس_بروسيس` | `flowline.core.process.Process` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_تشانج_ستاتوس` | `flowline.core.process.Process.change_status` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_جلب_ستاتوس` | `flowline.core.process.Process.get_status` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_جلب_قاموس` | `flowline.core.process.Process.get_dict` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ستاتوس` | `flowline.core.process.ProcessStatus` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_شغّل` | `flowline.core.process.Process.run` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_عند_فيليد` | `flowline.core.process.Process.on_failed` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_عند_كومبليتيد` | `flowline.core.process.Process.on_completed` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_كيل` | `flowline.core.process.Process.kill` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير` | `flowline.core.process.ProcessManager` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير_أضف_بروسيس` | `flowline.core.process.ProcessManager.add_process` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير_احذف_بروسيس` | `flowline.core.process.ProcessManager.remove_process` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير_جلب_أقصى_بروسيسيس` | `flowline.core.process.ProcessManager.get_max_processes` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير_جلب_بروسيس_قاموس` | `flowline.core.process.ProcessManager.get_process_dict` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير_جلب_بروسيس_قاموس_حسب_جبو` | `flowline.core.process.ProcessManager.get_process_dict_by_gpu` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير_سينتشرونيزيد` | `flowline.core.process.ProcessManager.synchronized` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير_ضبط_أقصى_بروسيسيس` | `flowline.core.process.ProcessManager.set_max_processes` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير_عند_بروسيس_حالة` | `flowline.core.process.ProcessManager.on_process_state` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير_كيل_بروسيس_حسب_جبو` | `flowline.core.process.ProcessManager.kill_process_by_gpu` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير_كيل_بروسيس_حسب_يد` | `flowline.core.process.ProcessManager.kill_process_by_id` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير_كيل_كل_بروسيسيس` | `flowline.core.process.ProcessManager.kill_all_processes` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير_هاف_سباك` | `flowline.core.process.ProcessManager.have_space` | دالة |
| `مكتبة_كور_بروسيس_بروسيس_ماناجير_يد_جينيراتور` | `flowline.core.process.ProcessManager.id_generator` | دالة |
| `مكتبة_كور_تاسك_تاسك` | `flowline.core.task.Task` | دالة |
| `مكتبة_كور_تاسك_تاسك_جلب_قاموس` | `flowline.core.task.Task.get_dict` | دالة |
| `مكتبة_كور_تاسك_تاسك_ستاتوس` | `flowline.core.task.TaskStatus` | دالة |
| `مكتبة_كور_تاسك_تاسك_ماناجير` | `flowline.core.task.TaskManager` | دالة |
| `مكتبة_كور_تاسك_تاسك_ماناجير_إنشاء_تاسك` | `flowline.core.task.TaskManager.create_task` | دالة |
| `مكتبة_كور_تاسك_تاسك_ماناجير_بوت_تاسك_يدس` | `flowline.core.task.TaskManager.put_task_ids` | دالة |
| `مكتبة_كور_تاسك_تاسك_ماناجير_جلب_التالي_تاسك` | `flowline.core.task.TaskManager.get_next_task` | دالة |
| `مكتبة_كور_تاسك_تاسك_ماناجير_جلب_تاسك_قاموس` | `flowline.core.task.TaskManager.get_task_dict` | دالة |
| `مكتبة_كور_تاسك_تاسك_ماناجير_حدّث_تاسك_يدس` | `flowline.core.task.TaskManager.update_task_ids` | دالة |
| `مكتبة_كور_تاسك_تاسك_ماناجير_سينتشرونيزيد` | `flowline.core.task.TaskManager.synchronized` | دالة |
| `مكتبة_كور_تاسك_تاسك_ماناجير_فورمات_تيدي_دف` | `flowline.core.task.TaskManager.format_tidy_df` | دالة |
| `مكتبة_كور_جبو_GPU` | `flowline.core.gpu.GPU` | دالة |
| `مكتبة_كور_جبو_GPU_جلب_قاموس` | `flowline.core.gpu.GPU.get_dict` | دالة |
| `مكتبة_كور_جبو_GPU_فلاش` | `flowline.core.gpu.GPU.flash` | دالة |
| `مكتبة_كور_جبو_GPU_ماناجير` | `flowline.core.gpu.GPU_Manager` | دالة |
| `مكتبة_كور_جبو_GPU_ماناجير_تشوس_جبو` | `flowline.core.gpu.GPU_Manager.choose_gpu` | دالة |
| `مكتبة_كور_جبو_GPU_ماناجير_جلب_أدنى_بروسيس_ميموري` | `flowline.core.gpu.GPU_Manager.get_min_process_memory` | دالة |
| `مكتبة_كور_جبو_GPU_ماناجير_جلب_جبو_قاموس` | `flowline.core.gpu.GPU_Manager.get_gpu_dict` | دالة |
| `مكتبة_كور_جبو_GPU_ماناجير_حدّث_وسير_بروسيس_نوم` | `flowline.core.gpu.GPU_Manager.update_user_process_num` | دالة |
| `مكتبة_كور_جبو_GPU_ماناجير_سويتش_جبو` | `flowline.core.gpu.GPU_Manager.switch_gpu` | دالة |
| `مكتبة_كور_جبو_GPU_ماناجير_سينتشرونيزيد` | `flowline.core.gpu.GPU_Manager.synchronized` | دالة |
| `مكتبة_كور_جبو_GPU_ماناجير_ضبط_أدنى_بروسيس_ميموري` | `flowline.core.gpu.GPU_Manager.set_min_process_memory` | دالة |
| `مكتبة_كور_جبو_GPU_ماناجير_فلاش_كل_جبو` | `flowline.core.gpu.GPU_Manager.flash_all_gpu` | دالة |
| `مكتبة_كور_جبو_GPU_معلومات` | `flowline.core.gpu.GPU_info` | دالة |
| `مكتبة_كور_جبو_GPU_معلومات_إلى_قاموس` | `flowline.core.gpu.GPU_info.to_dict` | دالة |
| `مكتبة_كور_جبو_جلب_جبو_عدد` | `flowline.core.gpu.get_gpu_count` | دالة |
| `مكتبة_وتيلس_بوبين_بروسيس` | `flowline.utils.PopenProcess` | دالة |
| `مكتبة_وتيلس_بوبين_بروسيس_فكب` | `flowline.utils.PopenProcess.fcb` | دالة |
| `مكتبة_وتيلس_سجل_سجل` | `flowline.utils.log.Log` | دالة |
| `مكتبة_وتيلس_سجل_سجل_خطأ` | `flowline.utils.log.Log.error` | دالة |
| `مكتبة_وتيلس_سجل_سجل_ديبوج` | `flowline.utils.log.Log.debug` | دالة |
| `مكتبة_وتيلس_سجل_سجل_معلومات` | `flowline.utils.log.Log.info` | دالة |
| `مكتبة_وتيلس_سجل_سجل_وارنينج` | `flowline.utils.log.Log.warning` | دالة |
| `مكتبة_إعداد_أساس_إعداد_DEBUG` | `flowline.config.BaseConfig.DEBUG` | ثابت |
| `مكتبة_إعداد_أساس_إعداد_افتراضي_LOOP_SLEEP_TIME` | `flowline.config.BaseConfig.DEFAULT_LOOP_SLEEP_TIME` | ثابت |
| `مكتبة_إعداد_أساس_إعداد_افتراضي_MAX_بروسيسيس` | `flowline.config.BaseConfig.DEFAULT_MAX_PROCESSES` | ثابت |
| `مكتبة_إعداد_أساس_إعداد_افتراضي_MIN_بروسيس_ميموري` | `flowline.config.BaseConfig.DEFAULT_MIN_PROCESS_MEMORY` | ثابت |
| `مكتبة_إعداد_برود_إعداد_DEBUG` | `flowline.config.ProdConfig.DEBUG` | ثابت |
| `مكتبة_إعداد_ديف_إعداد_DEBUG` | `flowline.config.DevConfig.DEBUG` | ثابت |
| `مكتبة_كور_بروسيس_بروسيس_ستاتوس_بيندينج` | `flowline.core.process.ProcessStatus.PENDING` | ثابت |
| `مكتبة_كور_بروسيس_بروسيس_ستاتوس_رونينج` | `flowline.core.process.ProcessStatus.RUNNING` | ثابت |
| `مكتبة_كور_بروسيس_بروسيس_ستاتوس_فيليد` | `flowline.core.process.ProcessStatus.FAILED` | ثابت |
| `مكتبة_كور_بروسيس_بروسيس_ستاتوس_كومبليتيد` | `flowline.core.process.ProcessStatus.COMPLETED` | ثابت |
| `مكتبة_كور_بروسيس_بروسيس_ستاتوس_كيليد` | `flowline.core.process.ProcessStatus.KILLED` | ثابت |
| `مكتبة_كور_بروسيس_بروسيس_ستاتوس_كيلينج` | `flowline.core.process.ProcessStatus.KILLING` | ثابت |
| `مكتبة_كور_تاسك_تاسك_ستاتوس_بيندينج` | `flowline.core.task.TaskStatus.PENDING` | ثابت |
| `مكتبة_كور_تاسك_تاسك_ستاتوس_رونينج` | `flowline.core.task.TaskStatus.RUNNING` | ثابت |
| `مكتبة_كور_تاسك_تاسك_ستاتوس_كومبليتيد` | `flowline.core.task.TaskStatus.COMPLETED` | ثابت |
