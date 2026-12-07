"""مولّد تلقائياً — مكتبة kiss_icp لـ APL.

مكتبة kiss_icp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kiss_icp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KISS_ICP_FUNCS = {
    "كيس_يكب_إعداد_إعداد_ادابتيف_ثريشولد_إعداد": "kiss_icp.config.config.AdaptiveThresholdConfig",
    "كيس_يكب_إعداد_إعداد_بيانات_إعداد": "kiss_icp.config.config.DataConfig",
    "كيس_يكب_إعداد_إعداد_ريجيستراتيون_إعداد": "kiss_icp.config.config.RegistrationConfig",
    "كيس_يكب_إعداد_إعداد_مابينج_إعداد": "kiss_icp.config.config.MappingConfig",
    "كيس_يكب_إعداد_بارسير_KISS_إعداد": "kiss_icp.config.parser.KISSConfig",
    "كيس_يكب_إعداد_بارسير_اكتب_إعداد": "kiss_icp.config.parser.write_config",
    "كيس_يكب_إعداد_بارسير_حمّل_إعداد": "kiss_icp.config.parser.load_config",
    "كيس_يكب_بريبروسيس_بريبروسيسور": "kiss_icp.preprocess.Preprocessor",
    "كيس_يكب_بريبروسيس_بريبروسيسور_بريبروسيس": "kiss_icp.preprocess.Preprocessor.preprocess",
    "كيس_يكب_بريبروسيس_جلب_بريبروسيسور": "kiss_icp.preprocess.get_preprocessor",
    "كيس_يكب_بيبيلين_ودوميتري_بيبيلين": "kiss_icp.pipeline.OdometryPipeline",
    "كيس_يكب_بيبيلين_ودوميتري_بيبيلين_ساف_بوسيس_توم_فورمات": "kiss_icp.pipeline.OdometryPipeline.save_poses_tum_format",
    "كيس_يكب_بيبيلين_ودوميتري_بيبيلين_ساف_بوسيس_كيتي_فورمات": "kiss_icp.pipeline.OdometryPipeline.save_poses_kitti_format",
    "كيس_يكب_بيبيلين_ودوميتري_بيبيلين_شغّل": "kiss_icp.pipeline.OdometryPipeline.run",
    "كيس_يكب_تولس_بروجريس_بار_جلب_بروجريس_بار": "kiss_icp.tools.progress_bar.get_progress_bar",
    "كيس_يكب_تولس_بوينت_كلاود_2_اقرأ_بوينت_كلاود": "kiss_icp.tools.point_cloud2.read_point_cloud",
    "كيس_يكب_تولس_بوينت_كلاود_2_اقرأ_بوينتس": "kiss_icp.tools.point_cloud2.read_points",
    "كيس_يكب_تولس_بوينت_كلاود_2_جلب_داتاتيب_اسم": "kiss_icp.tools.point_cloud2.get_datatype_name",
    "كيس_يكب_تولس_بوينت_كلاود_2_دتيب_فروم_فيلدس": "kiss_icp.tools.point_cloud2.dtype_from_fields",
    "كيس_يكب_تولس_بيبيلين_ريسولتس_بيبيلين_ريسولتس": "kiss_icp.tools.pipeline_results.PipelineResults",
    "كيس_يكب_تولس_بيبيلين_ريسولتس_بيبيلين_ريسولتس_ألحق": "kiss_icp.tools.pipeline_results.PipelineResults.append",
    "كيس_يكب_تولس_بيبيلين_ريسولتس_بيبيلين_ريسولتس_برينت": "kiss_icp.tools.pipeline_results.PipelineResults.print",
    "كيس_يكب_تولس_بيبيلين_ريسولتس_بيبيلين_ريسولتس_سجل_إلى_كونسول": "kiss_icp.tools.pipeline_results.PipelineResults.log_to_console",
    "كيس_يكب_تولس_بيبيلين_ريسولتس_بيبيلين_ريسولتس_سجل_إلى_ملف": "kiss_icp.tools.pipeline_results.PipelineResults.log_to_file",
    "كيس_يكب_تولس_بيبيلين_ريسولتس_بيبيلين_ريسولتس_يمبتي": "kiss_icp.tools.pipeline_results.PipelineResults.empty",
    "كيس_يكب_تولس_فيسواليزير_ستوب_فيسواليزير": "kiss_icp.tools.visualizer.StubVisualizer",
    "كيس_يكب_تولس_فيسواليزير_ستوب_فيسواليزير_حدّث": "kiss_icp.tools.visualizer.StubVisualizer.update",
    "كيس_يكب_تولس_فيسواليزير_كيسواليزير": "kiss_icp.tools.visualizer.Kissualizer",
    "كيس_يكب_تولس_فيسواليزير_كيسواليزير_حدّث": "kiss_icp.tools.visualizer.Kissualizer.update",
    "كيس_يكب_تولس_كمد_اسم_رد_نداء": "kiss_icp.tools.cmd.name_callback",
    "كيس_يكب_تولس_كمد_جويس_داتالودير": "kiss_icp.tools.cmd.guess_dataloader",
    "كيس_يكب_تولس_كمد_شغّل": "kiss_icp.tools.cmd.run",
    "كيس_يكب_تولس_كمد_فيرسيون_رد_نداء": "kiss_icp.tools.cmd.version_callback",
    "كيس_يكب_تولس_كمد_كيس_يكب_بيبيلين": "kiss_icp.tools.cmd.kiss_icp_pipeline",
    "كيس_يكب_ثريشولد_ادابتيف_ثريشولد": "kiss_icp.threshold.AdaptiveThreshold",
    "كيس_يكب_ثريشولد_ادابتيف_ثريشولد_جلب_ثريشولد": "kiss_icp.threshold.AdaptiveThreshold.get_threshold",
    "كيس_يكب_ثريشولد_ادابتيف_ثريشولد_حدّث_موديل_ديفياتيون": "kiss_icp.threshold.AdaptiveThreshold.update_model_deviation",
    "كيس_يكب_ثريشولد_ثابت_ثريشولد": "kiss_icp.threshold.FixedThreshold",
    "كيس_يكب_ثريشولد_ثابت_ثريشولد_جلب_ثريشولد": "kiss_icp.threshold.FixedThreshold.get_threshold",
    "كيس_يكب_ثريشولد_ثابت_ثريشولد_حدّث_موديل_ديفياتيون": "kiss_icp.threshold.FixedThreshold.update_model_deviation",
    "كيس_يكب_ثريشولد_جلب_ثريشولد_يستيماتور": "kiss_icp.threshold.get_threshold_estimator",
    "كيس_يكب_داتاسيتس_ابولو_ابولو_داتاسيت": "kiss_icp.datasets.apollo.ApolloDataset",
    "كيس_يكب_داتاسيتس_ابولو_ابولو_داتاسيت_اقرأ_بوسيس": "kiss_icp.datasets.apollo.ApolloDataset.read_poses",
    "كيس_يكب_داتاسيتس_ابولو_ابولو_داتاسيت_جلب_سكان": "kiss_icp.datasets.apollo.ApolloDataset.get_scan",
    "كيس_يكب_داتاسيتس_افيلابل_داتالوديرس": "kiss_icp.datasets.available_dataloaders",
    "كيس_يكب_داتاسيتس_اوستير_اوستير_داتالودير": "kiss_icp.datasets.ouster.OusterDataloader",
    "كيس_يكب_داتاسيتس_اوستير_اوستير_داتالودير_جلب_فراميس_تيميستامبس": "kiss_icp.datasets.ouster.OusterDataloader.get_frames_timestamps",
    "كيس_يكب_داتاسيتس_بوريس_بوريس_داتاسيت": "kiss_icp.datasets.boreas.BoreasDataset",
    "كيس_يكب_داتاسيتس_بوريس_بوريس_داتاسيت_اقرأ_بوينت_كلاود": "kiss_icp.datasets.boreas.BoreasDataset.read_point_cloud",
    "كيس_يكب_داتاسيتس_بوريس_بوريس_داتاسيت_جلب_ترانسفورماتيون_ماتريكس": "kiss_icp.datasets.boreas.BoreasDataset.get_transformation_matrix",
    "كيس_يكب_داتاسيتس_بوريس_بوريس_داتاسيت_جلب_تيميستامبس": "kiss_icp.datasets.boreas.BoreasDataset.get_timestamps",
    "كيس_يكب_داتاسيتس_بوريس_بوريس_داتاسيت_حمّل_بوسيس": "kiss_icp.datasets.boreas.BoreasDataset.load_poses",
    "كيس_يكب_داتاسيتس_تسلسل_داتالوديرس": "kiss_icp.datasets.sequence_dataloaders",
    "كيس_يكب_داتاسيتس_توم_TUM_داتاسيت": "kiss_icp.datasets.tum.TUMDataset",
    "كيس_يكب_داتاسيتس_توم_TUM_داتاسيت_جلب_فراميس_تيميستامبس": "kiss_icp.datasets.tum.TUMDataset.get_frames_timestamps",
    "كيس_يكب_داتاسيتس_توم_TUM_داتاسيت_حمّل_بوسيس": "kiss_icp.datasets.tum.TUMDataset.load_poses",
    "كيس_يكب_داتاسيتس_جومبابل_داتالوديرس": "kiss_icp.datasets.jumpable_dataloaders",
    "كيس_يكب_داتاسيتس_جينيريك_جينيريك_داتاسيت": "kiss_icp.datasets.generic.GenericDataset",
    "كيس_يكب_داتاسيتس_جينيريك_جينيريك_داتاسيت_اقرأ_بوينت_كلاود": "kiss_icp.datasets.generic.GenericDataset.read_point_cloud",
    "كيس_يكب_داتاسيتس_داتاسيت_فاكتوري": "kiss_icp.datasets.dataset_factory",
    "كيس_يكب_داتاسيتس_داتالودير_أنواع": "kiss_icp.datasets.dataloader_types",
    "كيس_يكب_داتاسيتس_روسباج_روسباج_داتاسيت": "kiss_icp.datasets.rosbag.RosbagDataset",
    "كيس_يكب_داتاسيتس_روسباج_روسباج_داتاسيت_إلى_سيك": "kiss_icp.datasets.rosbag.RosbagDataset.to_sec",
    "كيس_يكب_داتاسيتس_روسباج_روسباج_داتاسيت_تشيك_توبيك": "kiss_icp.datasets.rosbag.RosbagDataset.check_topic",
    "كيس_يكب_داتاسيتس_روسباج_روسباج_داتاسيت_جلب_فراميس_تيميستامبس": "kiss_icp.datasets.rosbag.RosbagDataset.get_frames_timestamps",
    "كيس_يكب_داتاسيتس_روسباج_روسباج_داتاسيت_ريسيت": "kiss_icp.datasets.rosbag.RosbagDataset.reset",
    "كيس_يكب_داتاسيتس_سوبورتيد_ملف_يكستينسيونس": "kiss_icp.datasets.supported_file_extensions",
    "كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت": "kiss_icp.datasets.kitti.KITTIOdometryDataset",
    "كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت_ابلي_كاليبراتيون": "kiss_icp.datasets.kitti.KITTIOdometryDataset.apply_calibration",
    "كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت_اقرأ_بوينت_كلاود": "kiss_icp.datasets.kitti.KITTIOdometryDataset.read_point_cloud",
    "كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت_اقرأ_كاليب_ملف": "kiss_icp.datasets.kitti.KITTIOdometryDataset.read_calib_file",
    "كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت_جلب_فراميس_تيميستامبس": "kiss_icp.datasets.kitti.KITTIOdometryDataset.get_frames_timestamps",
    "كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت_حمّل_بوسيس": "kiss_icp.datasets.kitti.KITTIOdometryDataset.load_poses",
    "كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت_سكانس": "kiss_icp.datasets.kitti.KITTIOdometryDataset.scans",
    "كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت": "kiss_icp.datasets.kitti_raw.KITTIRawDataset",
    "كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_اقرأ_بوينت_كلاود": "kiss_icp.datasets.kitti_raw.KITTIRawDataset.read_point_cloud",
    "كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_اقرأ_كاليب_ملف": "kiss_icp.datasets.kitti_raw.KITTIRawDataset.read_calib_file",
    "كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_بوس_فروم_وكستس_باكيت": "kiss_icp.datasets.kitti_raw.KITTIRawDataset.pose_from_oxts_packet",
    "كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_ترانسفورم_فروم_روت_ترانس": "kiss_icp.datasets.kitti_raw.KITTIRawDataset.transform_from_rot_trans",
    "كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_جلب_انجولار_فيلوسيتي": "kiss_icp.datasets.kitti_raw.KITTIRawDataset.get_angular_velocity",
    "كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_جلب_بينتشمارك_ينديسيس": "kiss_icp.datasets.kitti_raw.KITTIRawDataset.get_benchmark_indices",
    "كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_جلب_تيميستامبس": "kiss_icp.datasets.kitti_raw.KITTIRawDataset.get_timestamps",
    "كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_جلب_فيلوسيتيس": "kiss_icp.datasets.kitti_raw.KITTIRawDataset.get_velocities",
    "كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_جلب_لينير_فيلوسيتي": "kiss_icp.datasets.kitti_raw.KITTIRawDataset.get_linear_velocity",
    "كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_حمّل_وكستس_باكيتس_اند_بوسيس": "kiss_icp.datasets.kitti_raw.KITTIRawDataset.load_oxts_packets_and_poses",
    "كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_يمو_بوس_إلى_ليدار": "kiss_icp.datasets.kitti_raw.KITTIRawDataset.imu_pose_to_lidar",
    "كيس_يكب_داتاسيتس_مكاب_مكاب_داتالودير": "kiss_icp.datasets.mcap.McapDataloader",
    "كيس_يكب_داتاسيتس_مكاب_مكاب_داتالودير_تشيك_توبيك": "kiss_icp.datasets.mcap.McapDataloader.check_topic",
    "كيس_يكب_داتاسيتس_مكاب_مكاب_داتالودير_جلب_فراميس_تيميستامبس": "kiss_icp.datasets.mcap.McapDataloader.get_frames_timestamps",
    "كيس_يكب_داتاسيتس_مكاب_مكاب_داتالودير_ريسيت": "kiss_icp.datasets.mcap.McapDataloader.reset",
    "كيس_يكب_داتاسيتس_مكاب_مكاب_داتالودير_ستامب_إلى_سيك": "kiss_icp.datasets.mcap.McapDataloader.stamp_to_sec",
    "كيس_يكب_داتاسيتس_مولران_مولران_داتاسيت": "kiss_icp.datasets.mulran.MulranDataset",
    "كيس_يكب_داتاسيتس_مولران_مولران_داتاسيت_اقرأ_بوينت_كلاود": "kiss_icp.datasets.mulran.MulranDataset.read_point_cloud",
    "كيس_يكب_داتاسيتس_مولران_مولران_داتاسيت_جلب_تيميستامبس": "kiss_icp.datasets.mulran.MulranDataset.get_timestamps",
    "كيس_يكب_داتاسيتس_مولران_مولران_داتاسيت_حمّل_جت_بوسيس": "kiss_icp.datasets.mulran.MulranDataset.load_gt_poses",
    "كيس_يكب_داتاسيتس_نكد_نيوير_كوليج_داتاسيت": "kiss_icp.datasets.ncd.NewerCollegeDataset",
    "كيس_يكب_داتاسيتس_نكد_نيوير_كوليج_داتاسيت_جلب_بكد_فيليناميس": "kiss_icp.datasets.ncd.NewerCollegeDataset.get_pcd_filenames",
    "كيس_يكب_داتاسيتس_نكد_نيوير_كوليج_داتاسيت_جلب_تيميستامبس": "kiss_icp.datasets.ncd.NewerCollegeDataset.get_timestamps",
    "كيس_يكب_داتاسيتس_نكد_نيوير_كوليج_داتاسيت_جيتيتيم": "kiss_icp.datasets.ncd.NewerCollegeDataset.getitem",
    "كيس_يكب_داتاسيتس_نكد_نيوير_كوليج_داتاسيت_حمّل_جت_بوسيس": "kiss_icp.datasets.ncd.NewerCollegeDataset.load_gt_poses",
    "كيس_يكب_داتاسيتس_نكلت_NCLT_داتاسيت": "kiss_icp.datasets.nclt.NCLTDataset",
    "كيس_يكب_داتاسيتس_نكلت_NCLT_داتاسيت_اقرأ_بوينت_كلاود": "kiss_icp.datasets.nclt.NCLTDataset.read_point_cloud",
    "كيس_يكب_داتاسيتس_نكلت_NCLT_داتاسيت_حمّل_جت_بوسيس": "kiss_icp.datasets.nclt.NCLTDataset.load_gt_poses",
    "كيس_يكب_داتاسيتس_نكلت_NCLT_داتاسيت_حمّل_فاليد_تيميستامبس": "kiss_icp.datasets.nclt.NCLTDataset.load_valid_timestamps",
    "كيس_يكب_داتاسيتس_نوسينيس_نو_سينيس_داتاسيت": "kiss_icp.datasets.nuscenes.NuScenesDataset",
    "كيس_يكب_داتاسيتس_نوسينيس_نو_سينيس_داتاسيت_اقرأ_بوينت_كلاود": "kiss_icp.datasets.nuscenes.NuScenesDataset.read_point_cloud",
    "كيس_يكب_داتاسيتس_هيليبر_هي_لي_PR_داتاسيت": "kiss_icp.datasets.helipr.HeLiPRDataset",
    "كيس_يكب_داتاسيتس_هيليبر_هي_لي_PR_داتاسيت_اقرأ_بوينت_كلاود": "kiss_icp.datasets.helipr.HeLiPRDataset.read_point_cloud",
    "كيس_يكب_داتاسيتس_هيليبر_هي_لي_PR_داتاسيت_اقرأ_تيميستامبس": "kiss_icp.datasets.helipr.HeLiPRDataset.read_timestamps",
    "كيس_يكب_داتاسيتس_هيليبر_هي_لي_PR_داتاسيت_جلب_بيانات": "kiss_icp.datasets.helipr.HeLiPRDataset.get_data",
    "كيس_يكب_داتاسيتس_هيليبر_هي_لي_PR_داتاسيت_حمّل_بوسيس": "kiss_icp.datasets.helipr.HeLiPRDataset.load_poses",
    "كيس_يكب_ريجيستراتيون_جلب_ريجيستراتيون": "kiss_icp.registration.get_registration",
    "كيس_يكب_ريجيستراتيون_ريجيستراتيون": "kiss_icp.registration.Registration",
    "كيس_يكب_ريجيستراتيون_ريجيستراتيون_اليجن_بوينتس_إلى_طبّق": "kiss_icp.registration.Registration.align_points_to_map",
    "كيس_يكب_فوكسيليزاتيون_فوكسيل_دون_عينة": "kiss_icp.voxelization.voxel_down_sample",
    "كيس_يكب_كيس_يكب_كيس_ICP": "kiss_icp.kiss_icp.KissICP",
    "كيس_يكب_كيس_يكب_كيس_ICP_ريجيستير_فرام": "kiss_icp.kiss_icp.KissICP.register_frame",
    "كيس_يكب_كيس_يكب_كيس_ICP_فوكسيليز": "kiss_icp.kiss_icp.KissICP.voxelize",
    "كيس_يكب_مابينج_جلب_فوكسيل_هاش_طبّق": "kiss_icp.mapping.get_voxel_hash_map",
    "كيس_يكب_مابينج_فوكسيل_هاش_طبّق": "kiss_icp.mapping.VoxelHashMap",
    "كيس_يكب_مابينج_فوكسيل_هاش_طبّق_أضف_بوينتس": "kiss_icp.mapping.VoxelHashMap.add_points",
    "كيس_يكب_مابينج_فوكسيل_هاش_طبّق_احذف_فار_اوي_بوينتس": "kiss_icp.mapping.VoxelHashMap.remove_far_away_points",
    "كيس_يكب_مابينج_فوكسيل_هاش_طبّق_امسح": "kiss_icp.mapping.VoxelHashMap.clear",
    "كيس_يكب_مابينج_فوكسيل_هاش_طبّق_بوينت_كلاود": "kiss_icp.mapping.VoxelHashMap.point_cloud",
    "كيس_يكب_مابينج_فوكسيل_هاش_طبّق_حدّث": "kiss_icp.mapping.VoxelHashMap.update",
    "كيس_يكب_مابينج_فوكسيل_هاش_طبّق_يمبتي": "kiss_icp.mapping.VoxelHashMap.empty",
    "كيس_يكب_ميتريكس_ابسولوت_تراجيكتوري_خطأ": "kiss_icp.metrics.absolute_trajectory_error",
    "كيس_يكب_ميتريكس_تسلسل_خطأ": "kiss_icp.metrics.sequence_error",
}

KISS_ICP_CONSTS = {
    "كيس_يكب_تولس_بوينت_كلاود_2_DUMMY_FIELD_بريفيكس": "kiss_icp.tools.point_cloud2.DUMMY_FIELD_PREFIX",
    "كيس_يكب_تولس_فيسواليزير_FRAME_PTS_SIZE": "kiss_icp.tools.visualizer.FRAME_PTS_SIZE",
    "كيس_يكب_تولس_فيسواليزير_LOCAL_VIEW_بوتون": "kiss_icp.tools.visualizer.LOCAL_VIEW_BUTTON",
    "كيس_يكب_تولس_فيسواليزير_MAP_PTS_SIZE": "kiss_icp.tools.visualizer.MAP_PTS_SIZE",
    "كيس_يكب_تولس_فيسواليزير_NEXT_FRAME_بوتون": "kiss_icp.tools.visualizer.NEXT_FRAME_BUTTON",
    "كيس_يكب_تولس_فيسواليزير_PAUSE_بوتون": "kiss_icp.tools.visualizer.PAUSE_BUTTON",
    "كيس_يكب_تولس_فيسواليزير_QUIT_بوتون": "kiss_icp.tools.visualizer.QUIT_BUTTON",
    "كيس_يكب_تولس_فيسواليزير_START_بوتون": "kiss_icp.tools.visualizer.START_BUTTON",
    "كيس_يكب_تولس_فيسواليزير_جلوبال_VIEW_بوتون": "kiss_icp.tools.visualizer.GLOBAL_VIEW_BUTTON",
    "كيس_يكب_تولس_فيسواليزير_سكرينشوت_بوتون": "kiss_icp.tools.visualizer.SCREENSHOT_BUTTON",
    "كيس_يكب_تولس_فيسواليزير_سينتير_فيوبوينت_بوتون": "kiss_icp.tools.visualizer.CENTER_VIEWPOINT_BUTTON",
    "كيس_يكب_تولس_فيسواليزير_كيبوينتس_PTS_SIZE": "kiss_icp.tools.visualizer.KEYPOINTS_PTS_SIZE",
}

IMPORT_MODULES = ['kiss_icp', 'kiss_icp.config.config', 'kiss_icp.config.parser', 'kiss_icp.datasets', 'kiss_icp.datasets.apollo', 'kiss_icp.datasets.boreas', 'kiss_icp.datasets.generic', 'kiss_icp.datasets.helipr', 'kiss_icp.datasets.kitti', 'kiss_icp.datasets.kitti_raw', 'kiss_icp.datasets.mcap', 'kiss_icp.datasets.mulran', 'kiss_icp.datasets.ncd', 'kiss_icp.datasets.nclt', 'kiss_icp.datasets.nuscenes', 'kiss_icp.datasets.ouster', 'kiss_icp.datasets.rosbag', 'kiss_icp.datasets.tum', 'kiss_icp.kiss_icp', 'kiss_icp.mapping', 'kiss_icp.metrics', 'kiss_icp.pipeline', 'kiss_icp.preprocess', 'kiss_icp.registration', 'kiss_icp.threshold', 'kiss_icp.tools.cmd', 'kiss_icp.tools.pipeline_results', 'kiss_icp.tools.point_cloud2', 'kiss_icp.tools.progress_bar', 'kiss_icp.tools.visualizer', 'kiss_icp.voxelization']
IMPORT_CHECK = r"(?<![\w.])(?:kiss_icp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KISS_ICP_HELP = [
    "# kiss_icp - مكتبة kiss_icp للغة APL",
]

_KISS_ICP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kiss_icp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KISS_ICP_CONSTS:
        return KISS_ICP_CONSTS[word]
    if word in KISS_ICP_FUNCS:
        return KISS_ICP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KISS_ICP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KISS_ICP_TOKEN.sub(_kiss_icp_replace, text)
