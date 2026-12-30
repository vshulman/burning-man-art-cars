import bpy,os,shutil,sys,addon_utils
bpy.ops.wm.read_factory_settings(use_empty=True)
r=bpy.utils.user_resource('EXTENSIONS',path='user_default',create=True)
if not os.path.exists(r+'/mpfb'):shutil.copytree(os.path.expanduser('~/hum/mp'),r+'/mpfb')
if 'user_default' not in [x.module for x in bpy.context.preferences.extensions.repos]:
    bpy.context.preferences.extensions.repos.new(name='user_default',module='user_default')
m=addon_utils.enable('bl_ext.user_default.mpfb',default_set=True)
assert m,'mpfb did not load'
from bl_ext.user_default.mpfb.services.humanservice import HumanService as HS
from bl_ext.user_default.mpfb.services.targetservice import TargetService as TS
from bl_ext.user_default.mpfb.services.locationservice import LocationService as LS
from bl_ext.user_default.mpfb.services.assetservice import AssetService as AS
A=os.path.expanduser('~/hum/a')
