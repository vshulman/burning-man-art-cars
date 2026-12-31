import pycolmap as pc,os,shutil,time
t=time.time();W='/w/sf';shutil.rmtree(W,ignore_errors=True);os.makedirs(W);db=W+'/d.db'
eo=pc.FeatureExtractionOptions();eo.max_image_size=2400;eo.sift.max_num_features=12000;eo.sift.peak_threshold=.004
pc.extract_features(db,'/w/sfm',camera_mode=pc.CameraMode.PER_IMAGE,extraction_options=eo)
mo=pc.FeatureMatchingOptions();mo.guided_matching=True
pc.match_exhaustive(db,matching_options=mo);print('match',time.time()-t,flush=True)
R=pc.incremental_mapping(db,'/w/sfm',W+'/s')
for k,r in R.items():print(k,r.summary());print(sorted(i.name for i in r.images.values() if i.has_pose))
print(time.time()-t)
