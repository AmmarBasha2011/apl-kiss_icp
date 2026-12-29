Last updated: 2026-12-07

# مكتبة kiss_icp للغة APL

مكتبة kiss_icp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kiss_icp`.

## التثبيت

```
عمار مكتبة تحميل kiss_icp
```

أو من داخل مشروعك:

```apl
استورد kiss_icp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kiss_icp`، فلازم تكون متسطبة:

```
pip install kiss-icp
```

## الكلمات اللي بتضيفها

**140 عنصراً عربياً** (الدوال: 128، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كيس_يكب_إعداد_إعداد_ادابتيف_ثريشولد_إعداد` | `kiss_icp.config.config.AdaptiveThresholdConfig` | دالة |
| `كيس_يكب_إعداد_إعداد_بيانات_إعداد` | `kiss_icp.config.config.DataConfig` | دالة |
| `كيس_يكب_إعداد_إعداد_ريجيستراتيون_إعداد` | `kiss_icp.config.config.RegistrationConfig` | دالة |
| `كيس_يكب_إعداد_إعداد_مابينج_إعداد` | `kiss_icp.config.config.MappingConfig` | دالة |
| `كيس_يكب_إعداد_بارسير_KISS_إعداد` | `kiss_icp.config.parser.KISSConfig` | دالة |
| `كيس_يكب_إعداد_بارسير_اكتب_إعداد` | `kiss_icp.config.parser.write_config` | دالة |
| `كيس_يكب_إعداد_بارسير_حمّل_إعداد` | `kiss_icp.config.parser.load_config` | دالة |
| `كيس_يكب_بريبروسيس_بريبروسيسور` | `kiss_icp.preprocess.Preprocessor` | دالة |
| `كيس_يكب_بريبروسيس_بريبروسيسور_بريبروسيس` | `kiss_icp.preprocess.Preprocessor.preprocess` | دالة |
| `كيس_يكب_بريبروسيس_جلب_بريبروسيسور` | `kiss_icp.preprocess.get_preprocessor` | دالة |
| `كيس_يكب_بيبيلين_ودوميتري_بيبيلين` | `kiss_icp.pipeline.OdometryPipeline` | دالة |
| `كيس_يكب_بيبيلين_ودوميتري_بيبيلين_ساف_بوسيس_توم_فورمات` | `kiss_icp.pipeline.OdometryPipeline.save_poses_tum_format` | دالة |
| `كيس_يكب_بيبيلين_ودوميتري_بيبيلين_ساف_بوسيس_كيتي_فورمات` | `kiss_icp.pipeline.OdometryPipeline.save_poses_kitti_format` | دالة |
| `كيس_يكب_بيبيلين_ودوميتري_بيبيلين_شغّل` | `kiss_icp.pipeline.OdometryPipeline.run` | دالة |
| `كيس_يكب_تولس_بروجريس_بار_جلب_بروجريس_بار` | `kiss_icp.tools.progress_bar.get_progress_bar` | دالة |
| `كيس_يكب_تولس_بوينت_كلاود_2_اقرأ_بوينت_كلاود` | `kiss_icp.tools.point_cloud2.read_point_cloud` | دالة |
| `كيس_يكب_تولس_بوينت_كلاود_2_اقرأ_بوينتس` | `kiss_icp.tools.point_cloud2.read_points` | دالة |
| `كيس_يكب_تولس_بوينت_كلاود_2_جلب_داتاتيب_اسم` | `kiss_icp.tools.point_cloud2.get_datatype_name` | دالة |
| `كيس_يكب_تولس_بوينت_كلاود_2_دتيب_فروم_فيلدس` | `kiss_icp.tools.point_cloud2.dtype_from_fields` | دالة |
| `كيس_يكب_تولس_بيبيلين_ريسولتس_بيبيلين_ريسولتس` | `kiss_icp.tools.pipeline_results.PipelineResults` | دالة |
| `كيس_يكب_تولس_بيبيلين_ريسولتس_بيبيلين_ريسولتس_ألحق` | `kiss_icp.tools.pipeline_results.PipelineResults.append` | دالة |
| `كيس_يكب_تولس_بيبيلين_ريسولتس_بيبيلين_ريسولتس_برينت` | `kiss_icp.tools.pipeline_results.PipelineResults.print` | دالة |
| `كيس_يكب_تولس_بيبيلين_ريسولتس_بيبيلين_ريسولتس_سجل_إلى_كونسول` | `kiss_icp.tools.pipeline_results.PipelineResults.log_to_console` | دالة |
| `كيس_يكب_تولس_بيبيلين_ريسولتس_بيبيلين_ريسولتس_سجل_إلى_ملف` | `kiss_icp.tools.pipeline_results.PipelineResults.log_to_file` | دالة |
| `كيس_يكب_تولس_بيبيلين_ريسولتس_بيبيلين_ريسولتس_يمبتي` | `kiss_icp.tools.pipeline_results.PipelineResults.empty` | دالة |
| `كيس_يكب_تولس_فيسواليزير_ستوب_فيسواليزير` | `kiss_icp.tools.visualizer.StubVisualizer` | دالة |
| `كيس_يكب_تولس_فيسواليزير_ستوب_فيسواليزير_حدّث` | `kiss_icp.tools.visualizer.StubVisualizer.update` | دالة |
| `كيس_يكب_تولس_فيسواليزير_كيسواليزير` | `kiss_icp.tools.visualizer.Kissualizer` | دالة |
| `كيس_يكب_تولس_فيسواليزير_كيسواليزير_حدّث` | `kiss_icp.tools.visualizer.Kissualizer.update` | دالة |
| `كيس_يكب_تولس_كمد_اسم_رد_نداء` | `kiss_icp.tools.cmd.name_callback` | دالة |
| `كيس_يكب_تولس_كمد_جويس_داتالودير` | `kiss_icp.tools.cmd.guess_dataloader` | دالة |
| `كيس_يكب_تولس_كمد_شغّل` | `kiss_icp.tools.cmd.run` | دالة |
| `كيس_يكب_تولس_كمد_فيرسيون_رد_نداء` | `kiss_icp.tools.cmd.version_callback` | دالة |
| `كيس_يكب_تولس_كمد_كيس_يكب_بيبيلين` | `kiss_icp.tools.cmd.kiss_icp_pipeline` | دالة |
| `كيس_يكب_ثريشولد_ادابتيف_ثريشولد` | `kiss_icp.threshold.AdaptiveThreshold` | دالة |
| `كيس_يكب_ثريشولد_ادابتيف_ثريشولد_جلب_ثريشولد` | `kiss_icp.threshold.AdaptiveThreshold.get_threshold` | دالة |
| `كيس_يكب_ثريشولد_ادابتيف_ثريشولد_حدّث_موديل_ديفياتيون` | `kiss_icp.threshold.AdaptiveThreshold.update_model_deviation` | دالة |
| `كيس_يكب_ثريشولد_ثابت_ثريشولد` | `kiss_icp.threshold.FixedThreshold` | دالة |
| `كيس_يكب_ثريشولد_ثابت_ثريشولد_جلب_ثريشولد` | `kiss_icp.threshold.FixedThreshold.get_threshold` | دالة |
| `كيس_يكب_ثريشولد_ثابت_ثريشولد_حدّث_موديل_ديفياتيون` | `kiss_icp.threshold.FixedThreshold.update_model_deviation` | دالة |
| `كيس_يكب_ثريشولد_جلب_ثريشولد_يستيماتور` | `kiss_icp.threshold.get_threshold_estimator` | دالة |
| `كيس_يكب_داتاسيتس_ابولو_ابولو_داتاسيت` | `kiss_icp.datasets.apollo.ApolloDataset` | دالة |
| `كيس_يكب_داتاسيتس_ابولو_ابولو_داتاسيت_اقرأ_بوسيس` | `kiss_icp.datasets.apollo.ApolloDataset.read_poses` | دالة |
| `كيس_يكب_داتاسيتس_ابولو_ابولو_داتاسيت_جلب_سكان` | `kiss_icp.datasets.apollo.ApolloDataset.get_scan` | دالة |
| `كيس_يكب_داتاسيتس_افيلابل_داتالوديرس` | `kiss_icp.datasets.available_dataloaders` | دالة |
| `كيس_يكب_داتاسيتس_اوستير_اوستير_داتالودير` | `kiss_icp.datasets.ouster.OusterDataloader` | دالة |
| `كيس_يكب_داتاسيتس_اوستير_اوستير_داتالودير_جلب_فراميس_تيميستامبس` | `kiss_icp.datasets.ouster.OusterDataloader.get_frames_timestamps` | دالة |
| `كيس_يكب_داتاسيتس_بوريس_بوريس_داتاسيت` | `kiss_icp.datasets.boreas.BoreasDataset` | دالة |
| `كيس_يكب_داتاسيتس_بوريس_بوريس_داتاسيت_اقرأ_بوينت_كلاود` | `kiss_icp.datasets.boreas.BoreasDataset.read_point_cloud` | دالة |
| `كيس_يكب_داتاسيتس_بوريس_بوريس_داتاسيت_جلب_ترانسفورماتيون_ماتريكس` | `kiss_icp.datasets.boreas.BoreasDataset.get_transformation_matrix` | دالة |
| `كيس_يكب_داتاسيتس_بوريس_بوريس_داتاسيت_جلب_تيميستامبس` | `kiss_icp.datasets.boreas.BoreasDataset.get_timestamps` | دالة |
| `كيس_يكب_داتاسيتس_بوريس_بوريس_داتاسيت_حمّل_بوسيس` | `kiss_icp.datasets.boreas.BoreasDataset.load_poses` | دالة |
| `كيس_يكب_داتاسيتس_تسلسل_داتالوديرس` | `kiss_icp.datasets.sequence_dataloaders` | دالة |
| `كيس_يكب_داتاسيتس_توم_TUM_داتاسيت` | `kiss_icp.datasets.tum.TUMDataset` | دالة |
| `كيس_يكب_داتاسيتس_توم_TUM_داتاسيت_جلب_فراميس_تيميستامبس` | `kiss_icp.datasets.tum.TUMDataset.get_frames_timestamps` | دالة |
| `كيس_يكب_داتاسيتس_توم_TUM_داتاسيت_حمّل_بوسيس` | `kiss_icp.datasets.tum.TUMDataset.load_poses` | دالة |
| `كيس_يكب_داتاسيتس_جومبابل_داتالوديرس` | `kiss_icp.datasets.jumpable_dataloaders` | دالة |
| `كيس_يكب_داتاسيتس_جينيريك_جينيريك_داتاسيت` | `kiss_icp.datasets.generic.GenericDataset` | دالة |
| `كيس_يكب_داتاسيتس_جينيريك_جينيريك_داتاسيت_اقرأ_بوينت_كلاود` | `kiss_icp.datasets.generic.GenericDataset.read_point_cloud` | دالة |
| `كيس_يكب_داتاسيتس_داتاسيت_فاكتوري` | `kiss_icp.datasets.dataset_factory` | دالة |
| `كيس_يكب_داتاسيتس_داتالودير_أنواع` | `kiss_icp.datasets.dataloader_types` | دالة |
| `كيس_يكب_داتاسيتس_روسباج_روسباج_داتاسيت` | `kiss_icp.datasets.rosbag.RosbagDataset` | دالة |
| `كيس_يكب_داتاسيتس_روسباج_روسباج_داتاسيت_إلى_سيك` | `kiss_icp.datasets.rosbag.RosbagDataset.to_sec` | دالة |
| `كيس_يكب_داتاسيتس_روسباج_روسباج_داتاسيت_تشيك_توبيك` | `kiss_icp.datasets.rosbag.RosbagDataset.check_topic` | دالة |
| `كيس_يكب_داتاسيتس_روسباج_روسباج_داتاسيت_جلب_فراميس_تيميستامبس` | `kiss_icp.datasets.rosbag.RosbagDataset.get_frames_timestamps` | دالة |
| `كيس_يكب_داتاسيتس_روسباج_روسباج_داتاسيت_ريسيت` | `kiss_icp.datasets.rosbag.RosbagDataset.reset` | دالة |
| `كيس_يكب_داتاسيتس_سوبورتيد_ملف_يكستينسيونس` | `kiss_icp.datasets.supported_file_extensions` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت` | `kiss_icp.datasets.kitti.KITTIOdometryDataset` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت_ابلي_كاليبراتيون` | `kiss_icp.datasets.kitti.KITTIOdometryDataset.apply_calibration` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت_اقرأ_بوينت_كلاود` | `kiss_icp.datasets.kitti.KITTIOdometryDataset.read_point_cloud` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت_اقرأ_كاليب_ملف` | `kiss_icp.datasets.kitti.KITTIOdometryDataset.read_calib_file` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت_جلب_فراميس_تيميستامبس` | `kiss_icp.datasets.kitti.KITTIOdometryDataset.get_frames_timestamps` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت_حمّل_بوسيس` | `kiss_icp.datasets.kitti.KITTIOdometryDataset.load_poses` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_KITTI_ودوميتري_داتاسيت_سكانس` | `kiss_icp.datasets.kitti.KITTIOdometryDataset.scans` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت` | `kiss_icp.datasets.kitti_raw.KITTIRawDataset` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_اقرأ_بوينت_كلاود` | `kiss_icp.datasets.kitti_raw.KITTIRawDataset.read_point_cloud` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_اقرأ_كاليب_ملف` | `kiss_icp.datasets.kitti_raw.KITTIRawDataset.read_calib_file` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_بوس_فروم_وكستس_باكيت` | `kiss_icp.datasets.kitti_raw.KITTIRawDataset.pose_from_oxts_packet` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_ترانسفورم_فروم_روت_ترانس` | `kiss_icp.datasets.kitti_raw.KITTIRawDataset.transform_from_rot_trans` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_جلب_انجولار_فيلوسيتي` | `kiss_icp.datasets.kitti_raw.KITTIRawDataset.get_angular_velocity` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_جلب_بينتشمارك_ينديسيس` | `kiss_icp.datasets.kitti_raw.KITTIRawDataset.get_benchmark_indices` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_جلب_تيميستامبس` | `kiss_icp.datasets.kitti_raw.KITTIRawDataset.get_timestamps` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_جلب_فيلوسيتيس` | `kiss_icp.datasets.kitti_raw.KITTIRawDataset.get_velocities` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_جلب_لينير_فيلوسيتي` | `kiss_icp.datasets.kitti_raw.KITTIRawDataset.get_linear_velocity` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_حمّل_وكستس_باكيتس_اند_بوسيس` | `kiss_icp.datasets.kitti_raw.KITTIRawDataset.load_oxts_packets_and_poses` | دالة |
| `كيس_يكب_داتاسيتس_كيتي_راو_KITTI_راو_داتاسيت_يمو_بوس_إلى_ليدار` | `kiss_icp.datasets.kitti_raw.KITTIRawDataset.imu_pose_to_lidar` | دالة |
| `كيس_يكب_داتاسيتس_مكاب_مكاب_داتالودير` | `kiss_icp.datasets.mcap.McapDataloader` | دالة |
| `كيس_يكب_داتاسيتس_مكاب_مكاب_داتالودير_تشيك_توبيك` | `kiss_icp.datasets.mcap.McapDataloader.check_topic` | دالة |
| `كيس_يكب_داتاسيتس_مكاب_مكاب_داتالودير_جلب_فراميس_تيميستامبس` | `kiss_icp.datasets.mcap.McapDataloader.get_frames_timestamps` | دالة |
| `كيس_يكب_داتاسيتس_مكاب_مكاب_داتالودير_ريسيت` | `kiss_icp.datasets.mcap.McapDataloader.reset` | دالة |
| `كيس_يكب_داتاسيتس_مكاب_مكاب_داتالودير_ستامب_إلى_سيك` | `kiss_icp.datasets.mcap.McapDataloader.stamp_to_sec` | دالة |
| `كيس_يكب_داتاسيتس_مولران_مولران_داتاسيت` | `kiss_icp.datasets.mulran.MulranDataset` | دالة |
| `كيس_يكب_داتاسيتس_مولران_مولران_داتاسيت_اقرأ_بوينت_كلاود` | `kiss_icp.datasets.mulran.MulranDataset.read_point_cloud` | دالة |
| `كيس_يكب_داتاسيتس_مولران_مولران_داتاسيت_جلب_تيميستامبس` | `kiss_icp.datasets.mulran.MulranDataset.get_timestamps` | دالة |
| `كيس_يكب_داتاسيتس_مولران_مولران_داتاسيت_حمّل_جت_بوسيس` | `kiss_icp.datasets.mulran.MulranDataset.load_gt_poses` | دالة |
| `كيس_يكب_داتاسيتس_نكد_نيوير_كوليج_داتاسيت` | `kiss_icp.datasets.ncd.NewerCollegeDataset` | دالة |
| `كيس_يكب_داتاسيتس_نكد_نيوير_كوليج_داتاسيت_جلب_بكد_فيليناميس` | `kiss_icp.datasets.ncd.NewerCollegeDataset.get_pcd_filenames` | دالة |
| `كيس_يكب_داتاسيتس_نكد_نيوير_كوليج_داتاسيت_جلب_تيميستامبس` | `kiss_icp.datasets.ncd.NewerCollegeDataset.get_timestamps` | دالة |
| `كيس_يكب_داتاسيتس_نكد_نيوير_كوليج_داتاسيت_جيتيتيم` | `kiss_icp.datasets.ncd.NewerCollegeDataset.getitem` | دالة |
| `كيس_يكب_داتاسيتس_نكد_نيوير_كوليج_داتاسيت_حمّل_جت_بوسيس` | `kiss_icp.datasets.ncd.NewerCollegeDataset.load_gt_poses` | دالة |
| `كيس_يكب_داتاسيتس_نكلت_NCLT_داتاسيت` | `kiss_icp.datasets.nclt.NCLTDataset` | دالة |
| `كيس_يكب_داتاسيتس_نكلت_NCLT_داتاسيت_اقرأ_بوينت_كلاود` | `kiss_icp.datasets.nclt.NCLTDataset.read_point_cloud` | دالة |
| `كيس_يكب_داتاسيتس_نكلت_NCLT_داتاسيت_حمّل_جت_بوسيس` | `kiss_icp.datasets.nclt.NCLTDataset.load_gt_poses` | دالة |
| `كيس_يكب_داتاسيتس_نكلت_NCLT_داتاسيت_حمّل_فاليد_تيميستامبس` | `kiss_icp.datasets.nclt.NCLTDataset.load_valid_timestamps` | دالة |
| `كيس_يكب_داتاسيتس_نوسينيس_نو_سينيس_داتاسيت` | `kiss_icp.datasets.nuscenes.NuScenesDataset` | دالة |
| `كيس_يكب_داتاسيتس_نوسينيس_نو_سينيس_داتاسيت_اقرأ_بوينت_كلاود` | `kiss_icp.datasets.nuscenes.NuScenesDataset.read_point_cloud` | دالة |
| `كيس_يكب_داتاسيتس_هيليبر_هي_لي_PR_داتاسيت` | `kiss_icp.datasets.helipr.HeLiPRDataset` | دالة |
| `كيس_يكب_داتاسيتس_هيليبر_هي_لي_PR_داتاسيت_اقرأ_بوينت_كلاود` | `kiss_icp.datasets.helipr.HeLiPRDataset.read_point_cloud` | دالة |
| `كيس_يكب_داتاسيتس_هيليبر_هي_لي_PR_داتاسيت_اقرأ_تيميستامبس` | `kiss_icp.datasets.helipr.HeLiPRDataset.read_timestamps` | دالة |
| `كيس_يكب_داتاسيتس_هيليبر_هي_لي_PR_داتاسيت_جلب_بيانات` | `kiss_icp.datasets.helipr.HeLiPRDataset.get_data` | دالة |
| `كيس_يكب_داتاسيتس_هيليبر_هي_لي_PR_داتاسيت_حمّل_بوسيس` | `kiss_icp.datasets.helipr.HeLiPRDataset.load_poses` | دالة |
| `كيس_يكب_ريجيستراتيون_جلب_ريجيستراتيون` | `kiss_icp.registration.get_registration` | دالة |
| `كيس_يكب_ريجيستراتيون_ريجيستراتيون` | `kiss_icp.registration.Registration` | دالة |
| `كيس_يكب_ريجيستراتيون_ريجيستراتيون_اليجن_بوينتس_إلى_طبّق` | `kiss_icp.registration.Registration.align_points_to_map` | دالة |
| `كيس_يكب_فوكسيليزاتيون_فوكسيل_دون_عينة` | `kiss_icp.voxelization.voxel_down_sample` | دالة |
| `كيس_يكب_كيس_يكب_كيس_ICP` | `kiss_icp.kiss_icp.KissICP` | دالة |
| `كيس_يكب_كيس_يكب_كيس_ICP_ريجيستير_فرام` | `kiss_icp.kiss_icp.KissICP.register_frame` | دالة |
| `كيس_يكب_كيس_يكب_كيس_ICP_فوكسيليز` | `kiss_icp.kiss_icp.KissICP.voxelize` | دالة |
| `كيس_يكب_مابينج_جلب_فوكسيل_هاش_طبّق` | `kiss_icp.mapping.get_voxel_hash_map` | دالة |
| `كيس_يكب_مابينج_فوكسيل_هاش_طبّق` | `kiss_icp.mapping.VoxelHashMap` | دالة |
| `كيس_يكب_مابينج_فوكسيل_هاش_طبّق_أضف_بوينتس` | `kiss_icp.mapping.VoxelHashMap.add_points` | دالة |
| `كيس_يكب_مابينج_فوكسيل_هاش_طبّق_احذف_فار_اوي_بوينتس` | `kiss_icp.mapping.VoxelHashMap.remove_far_away_points` | دالة |
| `كيس_يكب_مابينج_فوكسيل_هاش_طبّق_امسح` | `kiss_icp.mapping.VoxelHashMap.clear` | دالة |
| `كيس_يكب_مابينج_فوكسيل_هاش_طبّق_بوينت_كلاود` | `kiss_icp.mapping.VoxelHashMap.point_cloud` | دالة |
| `كيس_يكب_مابينج_فوكسيل_هاش_طبّق_حدّث` | `kiss_icp.mapping.VoxelHashMap.update` | دالة |
| `كيس_يكب_مابينج_فوكسيل_هاش_طبّق_يمبتي` | `kiss_icp.mapping.VoxelHashMap.empty` | دالة |
| `كيس_يكب_ميتريكس_ابسولوت_تراجيكتوري_خطأ` | `kiss_icp.metrics.absolute_trajectory_error` | دالة |
| `كيس_يكب_ميتريكس_تسلسل_خطأ` | `kiss_icp.metrics.sequence_error` | دالة |
| `كيس_يكب_تولس_بوينت_كلاود_2_DUMMY_FIELD_بريفيكس` | `kiss_icp.tools.point_cloud2.DUMMY_FIELD_PREFIX` | ثابت |
| `كيس_يكب_تولس_فيسواليزير_FRAME_PTS_SIZE` | `kiss_icp.tools.visualizer.FRAME_PTS_SIZE` | ثابت |
| `كيس_يكب_تولس_فيسواليزير_LOCAL_VIEW_بوتون` | `kiss_icp.tools.visualizer.LOCAL_VIEW_BUTTON` | ثابت |
| `كيس_يكب_تولس_فيسواليزير_MAP_PTS_SIZE` | `kiss_icp.tools.visualizer.MAP_PTS_SIZE` | ثابت |
| `كيس_يكب_تولس_فيسواليزير_NEXT_FRAME_بوتون` | `kiss_icp.tools.visualizer.NEXT_FRAME_BUTTON` | ثابت |
| `كيس_يكب_تولس_فيسواليزير_PAUSE_بوتون` | `kiss_icp.tools.visualizer.PAUSE_BUTTON` | ثابت |
| `كيس_يكب_تولس_فيسواليزير_QUIT_بوتون` | `kiss_icp.tools.visualizer.QUIT_BUTTON` | ثابت |
| `كيس_يكب_تولس_فيسواليزير_START_بوتون` | `kiss_icp.tools.visualizer.START_BUTTON` | ثابت |
| `كيس_يكب_تولس_فيسواليزير_جلوبال_VIEW_بوتون` | `kiss_icp.tools.visualizer.GLOBAL_VIEW_BUTTON` | ثابت |
| `كيس_يكب_تولس_فيسواليزير_سكرينشوت_بوتون` | `kiss_icp.tools.visualizer.SCREENSHOT_BUTTON` | ثابت |
| `كيس_يكب_تولس_فيسواليزير_سينتير_فيوبوينت_بوتون` | `kiss_icp.tools.visualizer.CENTER_VIEWPOINT_BUTTON` | ثابت |
| `كيس_يكب_تولس_فيسواليزير_كيبوينتس_PTS_SIZE` | `kiss_icp.tools.visualizer.KEYPOINTS_PTS_SIZE` | ثابت |
