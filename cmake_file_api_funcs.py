"""مولّد تلقائياً — مكتبة cmake_file_api لـ APL.

مكتبة cmake_file_api للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cmake_file_api، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CMAKE_FILE_API_FUNCS = {
    "كماك_ملف_ابي_ريبلي_ف_1_ابي_C_ماك_ملف_ابي_V_1": "cmake_file_api.reply.v1.api.CMakeFileApiV1",
    "كماك_ملف_ابي_ريبلي_ف_1_ابي_C_ماك_ملف_ابي_V_1_جد_فهرس_مسار": "cmake_file_api.reply.v1.api.CMakeFileApiV1.find_index_path",
    "كماك_ملف_ابي_ريبلي_ف_1_ابي_C_ماك_ملف_ابي_V_1_فهرس": "cmake_file_api.reply.v1.api.CMakeFileApiV1.index",
    "كماك_ملف_ابي_ريبلي_ف_1_ابي_C_ماك_ملف_ابي_V_1_ينسبيكت": "cmake_file_api.reply.v1.api.CMakeFileApiV1.inspect",
    "كماك_ملف_ابي_ريبلي_ف_1_ابي_C_ماك_ملف_ابي_V_1_ينسبيكت_كل": "cmake_file_api.reply.v1.api.CMakeFileApiV1.inspect_all",
    "كماك_ملف_ابي_ريبلي_ف_1_ابي_C_ماك_ملف_ابي_V_1_ينسترومينت": "cmake_file_api.reply.v1.api.CMakeFileApiV1.instrument",
    "كماك_ملف_ابي_ريبلي_ف_1_ابي_C_ماك_ملف_ابي_V_1_ينسترومينت_كل": "cmake_file_api.reply.v1.api.CMakeFileApiV1.instrument_all",
    "كماك_ملف_ابي_ريبلي_فهرس_ف_1_C_ماك_باثس": "cmake_file_api.reply.index.v1.CMakePaths",
    "كماك_ملف_ابي_ريبلي_فهرس_ف_1_C_ماك_باثس_فروم_قاموس": "cmake_file_api.reply.index.v1.CMakePaths.from_dict",
    "كماك_ملف_ابي_ريبلي_فهرس_ف_1_C_ماك_جينيراتور": "cmake_file_api.reply.index.v1.CMakeGenerator",
    "كماك_ملف_ابي_ريبلي_فهرس_ف_1_C_ماك_جينيراتور_فروم_قاموس": "cmake_file_api.reply.index.v1.CMakeGenerator.from_dict",
    "كماك_ملف_ابي_ريبلي_فهرس_ف_1_C_ماك_ريبلي": "cmake_file_api.reply.index.v1.CMakeReply",
    "كماك_ملف_ابي_ريبلي_فهرس_ف_1_C_ماك_ريبلي_فروم_قاموس": "cmake_file_api.reply.index.v1.CMakeReply.from_dict",
    "كماك_ملف_ابي_ريبلي_فهرس_ف_1_C_ماك_ريبلي_ملف_V_1": "cmake_file_api.reply.index.v1.CMakeReplyFileV1",
    "كماك_ملف_ابي_ريبلي_فهرس_ف_1_C_ماك_ريبلي_ملف_V_1_فروم_قاموس": "cmake_file_api.reply.index.v1.CMakeReplyFileV1.from_dict",
    "كماك_ملف_ابي_ريبلي_فهرس_ف_1_C_ماك_ريبلي_ملف_V_1_فروم_مسار": "cmake_file_api.reply.index.v1.CMakeReplyFileV1.from_path",
    "كماك_ملف_ابي_ريبلي_فهرس_ف_1_C_ماك_فيرسيون": "cmake_file_api.reply.index.v1.CMakeVersion",
    "كماك_ملف_ابي_ريبلي_فهرس_ف_1_C_ماك_فيرسيون_فروم_قاموس": "cmake_file_api.reply.index.v1.CMakeVersion.from_dict",
    "كماك_ملف_ابي_ريبلي_فهرس_ف_1_C_ماك_معلومات": "cmake_file_api.reply.index.v1.CMakeInfo",
    "كماك_ملف_ابي_ريبلي_فهرس_ف_1_C_ماك_معلومات_فروم_قاموس": "cmake_file_api.reply.index.v1.CMakeInfo.from_dict",
    "كماك_ملف_ابي_ريبلي_فهرس_ملف_ف_1_C_ماك_ريبلي_ملف_ريفيرينك_V_1": "cmake_file_api.reply.index.file.v1.CMakeReplyFileReferenceV1",
    "كماك_ملف_ابي_ريبلي_فهرس_ملف_ف_1_C_ماك_ريبلي_ملف_ريفيرينك_V_1_فروم_قاموس": "cmake_file_api.reply.index.file.v1.CMakeReplyFileReferenceV1.from_dict",
    "كماك_ملف_ابي_كماك_C_ماك_بروجيكت": "cmake_file_api.cmake.CMakeProject",
    "كماك_ملف_ابي_كماك_C_ماك_بروجيكت_ريكونفيجور": "cmake_file_api.cmake.CMakeProject.reconfigure",
    "كماك_ملف_ابي_كماك_C_ماك_بروجيكت_كونفيجور": "cmake_file_api.cmake.CMakeProject.configure",
    "كماك_ملف_ابي_كماك_C_ماك_بروجيكت_موست_ريسينت_ابي_فيرسيون": "cmake_file_api.cmake.CMakeProject.most_recent_api_version",
    "كماك_ملف_ابي_كيندس_ابي_C_ماك_ابي_نوع": "cmake_file_api.kinds.api.CMakeApiType",
    "كماك_ملف_ابي_كيندس_ابي_C_ماك_ابي_نوع_فروم_مسار": "cmake_file_api.kinds.api.CMakeApiType.from_path",
    "كماك_ملف_ابي_كيندس_تولتشينس_ف_1_C_ماك_تولتشين": "cmake_file_api.kinds.toolchains.v1.CMakeToolchain",
    "كماك_ملف_ابي_كيندس_تولتشينس_ف_1_C_ماك_تولتشين_فروم_قاموس": "cmake_file_api.kinds.toolchains.v1.CMakeToolchain.from_dict",
    "كماك_ملف_ابي_كيندس_تولتشينس_ف_1_C_ماك_تولتشين_كومبيلير": "cmake_file_api.kinds.toolchains.v1.CMakeToolchainCompiler",
    "كماك_ملف_ابي_كيندس_تولتشينس_ف_1_C_ماك_تولتشين_كومبيلير_فروم_قاموس": "cmake_file_api.kinds.toolchains.v1.CMakeToolchainCompiler.from_dict",
    "كماك_ملف_ابي_كيندس_تولتشينس_ف_1_C_ماك_تولتشين_كومبيلير_يمبليسيت": "cmake_file_api.kinds.toolchains.v1.CMakeToolchainCompilerImplicit",
    "كماك_ملف_ابي_كيندس_تولتشينس_ف_1_C_ماك_تولتشين_كومبيلير_يمبليسيت_فروم_قاموس": "cmake_file_api.kinds.toolchains.v1.CMakeToolchainCompilerImplicit.from_dict",
    "كماك_ملف_ابي_كيندس_تولتشينس_ف_1_تولتشينس_V_1": "cmake_file_api.kinds.toolchains.v1.ToolchainsV1",
    "كماك_ملف_ابي_كيندس_تولتشينس_ف_1_تولتشينس_V_1_فروم_قاموس": "cmake_file_api.kinds.toolchains.v1.ToolchainsV1.from_dict",
    "كماك_ملف_ابي_كيندس_تولتشينس_ف_1_تولتشينس_V_1_فروم_مسار": "cmake_file_api.kinds.toolchains.v1.ToolchainsV1.from_path",
    "كماك_ملف_ابي_كيندس_ذاكرة_مؤقتة_ف_2_ذاكرة_مؤقتة_V_2": "cmake_file_api.kinds.cache.v2.CacheV2",
    "كماك_ملف_ابي_كيندس_ذاكرة_مؤقتة_ف_2_ذاكرة_مؤقتة_V_2_فروم_قاموس": "cmake_file_api.kinds.cache.v2.CacheV2.from_dict",
    "كماك_ملف_ابي_كيندس_ذاكرة_مؤقتة_ف_2_ذاكرة_مؤقتة_V_2_فروم_مسار": "cmake_file_api.kinds.cache.v2.CacheV2.from_path",
    "كماك_ملف_ابي_كيندس_ذاكرة_مؤقتة_ف_2_ذاكرة_مؤقتة_ينتري": "cmake_file_api.kinds.cache.v2.CacheEntry",
    "كماك_ملف_ابي_كيندس_ذاكرة_مؤقتة_ف_2_ذاكرة_مؤقتة_ينتري_بروبيرتي": "cmake_file_api.kinds.cache.v2.CacheEntryProperty",
    "كماك_ملف_ابي_كيندس_ذاكرة_مؤقتة_ف_2_ذاكرة_مؤقتة_ينتري_بروبيرتي_فروم_قاموس": "cmake_file_api.kinds.cache.v2.CacheEntryProperty.from_dict",
    "كماك_ملف_ابي_كيندس_ذاكرة_مؤقتة_ف_2_ذاكرة_مؤقتة_ينتري_فروم_قاموس": "cmake_file_api.kinds.cache.v2.CacheEntry.from_dict",
    "كماك_ملف_ابي_كيندس_ذاكرة_مؤقتة_ف_2_ذاكرة_مؤقتة_ينتري_نوع": "cmake_file_api.kinds.cache.v2.CacheEntryType",
    "كماك_ملف_ابي_كيندس_كماك_فيليس_ف_1_C_ماك_فيليس_V_1": "cmake_file_api.kinds.cmakeFiles.v1.CMakeFilesV1",
    "كماك_ملف_ابي_كيندس_كماك_فيليس_ف_1_C_ماك_فيليس_V_1_فروم_قاموس": "cmake_file_api.kinds.cmakeFiles.v1.CMakeFilesV1.from_dict",
    "كماك_ملف_ابي_كيندس_كماك_فيليس_ف_1_C_ماك_فيليس_V_1_فروم_مسار": "cmake_file_api.kinds.cmakeFiles.v1.CMakeFilesV1.from_path",
    "كماك_ملف_ابي_كيندس_كماك_فيليس_ف_1_C_ماك_فيليس_ينبوت": "cmake_file_api.kinds.cmakeFiles.v1.CMakeFilesInput",
    "كماك_ملف_ابي_كيندس_كماك_فيليس_ف_1_C_ماك_فيليس_ينبوت_فروم_قاموس": "cmake_file_api.kinds.cmakeFiles.v1.CMakeFilesInput.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_ارتشيف_فراجمينت_رول": "cmake_file_api.kinds.codemodel.target.v2.ArchiveFragmentRole",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_باكتراك_جراف": "cmake_file_api.kinds.codemodel.target.v2.BacktraceGraph",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_باكتراك_جراف_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.BacktraceGraph.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_باكتراك_نود": "cmake_file_api.kinds.codemodel.target.v2.BacktraceNode",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_باكتراك_نود_حدّث_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.BacktraceNode.update_from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_باكتراك_نود_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.BacktraceNode.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ارتشيف": "cmake_file_api.kinds.codemodel.target.v2.TargetArchive",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ارتشيف_فراجمينت": "cmake_file_api.kinds.codemodel.target.v2.TargetArchiveFragment",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ارتشيف_فراجمينت_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetArchiveFragment.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ارتشيف_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetArchive.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ديبيندينسي": "cmake_file_api.kinds.codemodel.target.v2.TargetDependency",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ديبيندينسي_حدّث_ديبيندينسي": "cmake_file_api.kinds.codemodel.target.v2.TargetDependency.update_dependency",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ديبيندينسي_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetDependency.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ديستيناتيون": "cmake_file_api.kinds.codemodel.target.v2.TargetDestination",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ديستيناتيون_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetDestination.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ساورك": "cmake_file_api.kinds.codemodel.target.v2.TargetSource",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ساورك_جمّع": "cmake_file_api.kinds.codemodel.target.v2.TargetSourceGroup",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ساورك_جمّع_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetSourceGroup.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ساورك_حدّث_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetSource.update_from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ساورك_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetSource.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_كومبيل_جمّع": "cmake_file_api.kinds.codemodel.target.v2.TargetCompileGroup",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_PCH": "cmake_file_api.kinds.codemodel.target.v2.TargetCompileGroupPCH",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_PCH_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetCompileGroupPCH.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_تضمين": "cmake_file_api.kinds.codemodel.target.v2.TargetCompileGroupInclude",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_تضمين_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetCompileGroupInclude.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_ديفين": "cmake_file_api.kinds.codemodel.target.v2.TargetCompileGroupDefine",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_ديفين_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetCompileGroupDefine.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetCompileGroup.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_كومبيل_فراجمينت": "cmake_file_api.kinds.codemodel.target.v2.TargetCompileFragment",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_كومبيل_فراجمينت_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetCompileFragment.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_لانجواج_ستاندارد": "cmake_file_api.kinds.codemodel.target.v2.TargetLanguageStandard",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_لانجواج_ستاندارد_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetLanguageStandard.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_لينك": "cmake_file_api.kinds.codemodel.target.v2.TargetLink",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_لينك_فراجمينت": "cmake_file_api.kinds.codemodel.target.v2.TargetLinkFragment",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_لينك_فراجمينت_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetLinkFragment.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_لينك_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetLink.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_نوع": "cmake_file_api.kinds.codemodel.target.v2.TargetType",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ينستال": "cmake_file_api.kinds.codemodel.target.v2.TargetInstall",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_تارجيت_ينستال_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.TargetInstall.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_كوديموديل_تارجيت_V_2": "cmake_file_api.kinds.codemodel.target.v2.CodemodelTargetV2",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_كوديموديل_تارجيت_V_2_حدّث_ديبيندينسيس": "cmake_file_api.kinds.codemodel.target.v2.CodemodelTargetV2.update_dependencies",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_كوديموديل_تارجيت_V_2_فروم_قاموس": "cmake_file_api.kinds.codemodel.target.v2.CodemodelTargetV2.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_كوديموديل_تارجيت_V_2_فروم_مسار": "cmake_file_api.kinds.codemodel.target.v2.CodemodelTargetV2.from_path",
    "كماك_ملف_ابي_كيندس_كوديموديل_تارجيت_ف_2_لينك_فراجمينت_رول": "cmake_file_api.kinds.codemodel.target.v2.LinkFragmentRole",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_C_ماك_بروجيكت": "cmake_file_api.kinds.codemodel.v2.CMakeProject",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_C_ماك_بروجيكت_حدّث_فروم_قاموس": "cmake_file_api.kinds.codemodel.v2.CMakeProject.update_from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_C_ماك_بروجيكت_فروم_قاموس": "cmake_file_api.kinds.codemodel.v2.CMakeProject.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_C_ماك_تارجيت": "cmake_file_api.kinds.codemodel.v2.CMakeTarget",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_C_ماك_تارجيت_حدّث_ديبيندينسيس": "cmake_file_api.kinds.codemodel.v2.CMakeTarget.update_dependencies",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_C_ماك_تارجيت_فروم_قاموس": "cmake_file_api.kinds.codemodel.v2.CMakeTarget.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_C_ماك_ديريكتوري": "cmake_file_api.kinds.codemodel.v2.CMakeDirectory",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_C_ماك_ديريكتوري_حدّث_فروم_قاموس": "cmake_file_api.kinds.codemodel.v2.CMakeDirectory.update_from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_C_ماك_ديريكتوري_فروم_قاموس": "cmake_file_api.kinds.codemodel.v2.CMakeDirectory.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_C_ماك_كونفيجوراتيون": "cmake_file_api.kinds.codemodel.v2.CMakeConfiguration",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_C_ماك_كونفيجوراتيون_فروم_قاموس": "cmake_file_api.kinds.codemodel.v2.CMakeConfiguration.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_كوديموديل_V_2": "cmake_file_api.kinds.codemodel.v2.CodemodelV2",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_كوديموديل_V_2_جلب_كونفيجوراتيون": "cmake_file_api.kinds.codemodel.v2.CodemodelV2.get_configuration",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_كوديموديل_V_2_فروم_قاموس": "cmake_file_api.kinds.codemodel.v2.CodemodelV2.from_dict",
    "كماك_ملف_ابي_كيندس_كوديموديل_ف_2_كوديموديل_V_2_فروم_مسار": "cmake_file_api.kinds.codemodel.v2.CodemodelV2.from_path",
    "كماك_ملف_ابي_كيندس_كومون_C_ماك_ساورك_بويلد_باثس": "cmake_file_api.kinds.common.CMakeSourceBuildPaths",
    "كماك_ملف_ابي_كيندس_كومون_C_ماك_ساورك_بويلد_باثس_فروم_قاموس": "cmake_file_api.kinds.common.CMakeSourceBuildPaths.from_dict",
    "كماك_ملف_ابي_كيندس_كومون_فيرسيون_ماجور_مينور": "cmake_file_api.kinds.common.VersionMajorMinor",
    "كماك_ملف_ابي_كيندس_كومون_فيرسيون_ماجور_مينور_فروم_قاموس": "cmake_file_api.kinds.common.VersionMajorMinor.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_ارتشيف_فراجمينت_رول": "cmake_file_api.kinds.configureLog.target.v2.ArchiveFragmentRole",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_باكتراك_جراف": "cmake_file_api.kinds.configureLog.target.v2.BacktraceGraph",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_باكتراك_جراف_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.BacktraceGraph.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_باكتراك_نود": "cmake_file_api.kinds.configureLog.target.v2.BacktraceNode",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_باكتراك_نود_حدّث_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.BacktraceNode.update_from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_باكتراك_نود_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.BacktraceNode.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ارتشيف": "cmake_file_api.kinds.configureLog.target.v2.TargetArchive",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ارتشيف_فراجمينت": "cmake_file_api.kinds.configureLog.target.v2.TargetArchiveFragment",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ارتشيف_فراجمينت_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetArchiveFragment.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ارتشيف_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetArchive.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ديبيندينسي": "cmake_file_api.kinds.configureLog.target.v2.TargetDependency",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ديبيندينسي_حدّث_ديبيندينسي": "cmake_file_api.kinds.configureLog.target.v2.TargetDependency.update_dependency",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ديبيندينسي_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetDependency.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ديستيناتيون": "cmake_file_api.kinds.configureLog.target.v2.TargetDestination",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ديستيناتيون_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetDestination.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ساورك": "cmake_file_api.kinds.configureLog.target.v2.TargetSource",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ساورك_جمّع": "cmake_file_api.kinds.configureLog.target.v2.TargetSourceGroup",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ساورك_جمّع_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetSourceGroup.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ساورك_حدّث_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetSource.update_from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ساورك_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetSource.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_كومبيل_جمّع": "cmake_file_api.kinds.configureLog.target.v2.TargetCompileGroup",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_PCH": "cmake_file_api.kinds.configureLog.target.v2.TargetCompileGroupPCH",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_PCH_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetCompileGroupPCH.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_تضمين": "cmake_file_api.kinds.configureLog.target.v2.TargetCompileGroupInclude",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_تضمين_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetCompileGroupInclude.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_ديفين": "cmake_file_api.kinds.configureLog.target.v2.TargetCompileGroupDefine",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_ديفين_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetCompileGroupDefine.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_كومبيل_جمّع_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetCompileGroup.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_كومبيل_فراجمينت": "cmake_file_api.kinds.configureLog.target.v2.TargetCompileFragment",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_كومبيل_فراجمينت_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetCompileFragment.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_لينك": "cmake_file_api.kinds.configureLog.target.v2.TargetLink",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_لينك_فراجمينت": "cmake_file_api.kinds.configureLog.target.v2.TargetLinkFragment",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_لينك_فراجمينت_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetLinkFragment.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_لينك_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetLink.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_نوع": "cmake_file_api.kinds.configureLog.target.v2.TargetType",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ينستال": "cmake_file_api.kinds.configureLog.target.v2.TargetInstall",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_تارجيت_ينستال_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.TargetInstall.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_كوديموديل_تارجيت_V_2": "cmake_file_api.kinds.configureLog.target.v2.CodemodelTargetV2",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_كوديموديل_تارجيت_V_2_حدّث_ديبيندينسيس": "cmake_file_api.kinds.configureLog.target.v2.CodemodelTargetV2.update_dependencies",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_كوديموديل_تارجيت_V_2_فروم_قاموس": "cmake_file_api.kinds.configureLog.target.v2.CodemodelTargetV2.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_كوديموديل_تارجيت_V_2_فروم_مسار": "cmake_file_api.kinds.configureLog.target.v2.CodemodelTargetV2.from_path",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_تارجيت_ف_2_لينك_فراجمينت_رول": "cmake_file_api.kinds.configureLog.target.v2.LinkFragmentRole",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_ف_1_كونفيجور_سجل_V_1": "cmake_file_api.kinds.configureLog.v1.ConfigureLogV1",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_ف_1_كونفيجور_سجل_V_1_فروم_قاموس": "cmake_file_api.kinds.configureLog.v1.ConfigureLogV1.from_dict",
    "كماك_ملف_ابي_كيندس_كونفيجور_سجل_ف_1_كونفيجور_سجل_V_1_فروم_مسار": "cmake_file_api.kinds.configureLog.v1.ConfigureLogV1.from_path",
    "كماك_ملف_ابي_كيندس_كيند_وبجيكت_كيند": "cmake_file_api.kinds.kind.ObjectKind",
    "كماك_ملف_ابي_يرورس_C_ماك_استثناء": "cmake_file_api.errors.CMakeException",
}

CMAKE_FILE_API_CONSTS = {
}

IMPORT_MODULES = ['cmake_file_api', 'cmake_file_api.cmake', 'cmake_file_api.errors', 'cmake_file_api.kinds.api', 'cmake_file_api.kinds.cache.v2', 'cmake_file_api.kinds.cmakeFiles.v1', 'cmake_file_api.kinds.codemodel.target.v2', 'cmake_file_api.kinds.codemodel.v2', 'cmake_file_api.kinds.common', 'cmake_file_api.kinds.configureLog.target.v2', 'cmake_file_api.kinds.configureLog.v1', 'cmake_file_api.kinds.kind', 'cmake_file_api.kinds.toolchains.v1', 'cmake_file_api.reply.index.file.v1', 'cmake_file_api.reply.index.v1', 'cmake_file_api.reply.v1.api']
IMPORT_CHECK = r"(?<![\w.])(?:cmake_file_api)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CMAKE_FILE_API_HELP = [
    "# cmake_file_api - مكتبة cmake_file_api للغة APL",
]

_CMAKE_FILE_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cmake_file_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CMAKE_FILE_API_CONSTS:
        return CMAKE_FILE_API_CONSTS[word]
    if word in CMAKE_FILE_API_FUNCS:
        return CMAKE_FILE_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CMAKE_FILE_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CMAKE_FILE_API_TOKEN.sub(_cmake_file_api_replace, text)
