# attachment points to add, per car: point -> distance from the rear bumper (spoiler), front bumper (bonnet) or y position (roof)
SP3=['spl_b_mab_m','spl_b_bab_m','spl_b_bbb_m']; LIP=['spl_b_bar_l','spl_b_bbr_l','spl_b_mar_m']
BN=['bnt_b_sc_m','bnt_b_sc_l','bnt_b_sc_p_m','bnt_b_sc_p_l']; RF=['rf_b_sc_r']; EX=['exh_b_l','exh_b_t','exh_b_ts']; EXM=['exh_b_l','exh_b_m','exh_b_t']
POINTS={
 'sabre':{'ug_spoiler':.45,'ug_bonnet':1.35,'ug_roof':None},'banshee':{'ug_spoiler':.50,'ug_bonnet':1.25},
 'buffalo':{'ug_spoiler':.40,'ug_bonnet':1.35},'alpha':{'ug_spoiler':.33,'ug_bonnet':1.3},'feltzer':{'ug_spoiler':.3,'ug_bonnet':1.3},
 'fortune':{'ug_spoiler':.35,'ug_bonnet':1.2,'ug_roof':None},'esperant':{'ug_spoiler':.4,'ug_bonnet':1.4,'ug_roof':None},
 'admiral':{'ug_spoiler':.28,'ug_bonnet':1.3,'ug_roof':None},'elegant':{'ug_spoiler':.32,'ug_bonnet':1.3},'tahoma':{'ug_spoiler':.4,'ug_bonnet':1.5,'ug_roof':None},
 'voodoo':{'ug_bonnet':1.4,'ug_roof':None},'bullet':{'ug_spoiler':.33,'ug_roof':None},'infernus':{'ug_roof':None}}
ADD={
 'sabre':SP3+LIP[:1]+BN+RF+EX,'banshee':SP3+LIP[:1]+BN,'buffalo':SP3+LIP[:1]+BN,'alpha':SP3+LIP[:1]+BN,'feltzer':SP3+LIP[:1]+BN,
 'fortune':SP3+LIP[:1]+BN+RF+EX,'esperant':SP3+LIP[:1]+BN+RF+EX,'admiral':SP3+LIP[:1]+BN+RF+EX,'elegant':SP3+LIP[:1]+BN+EX,'tahoma':SP3+LIP[:1]+BN+RF+EX,
 'voodoo':BN+RF,'bullet':SP3+LIP[:1]+RF,'infernus':RF,
 'euros':SP3+LIP[:1]+BN+EX,'huntley':['spl_b_bbr_m','spl_b_mar_m']+RF+EXM,'solair':['spl_b_bbr_m','spl_b_mar_m','spl_b_bar_l','wg_l_b_ssk','bntl_b_ov','bntl_b_sq','lgt_b_rspt','lgt_b_sspt']+EXM,
 'sadler':['spl_b_bbr_m','spl_b_mar_m','wg_l_b_ssk','bntl_b_ov','bntl_b_sq']+RF+['nto_b_l','nto_b_s','nto_b_tw'],
 'supergt':EX,'comet':EX,'glendale':EXM,'oceanic':EXM,'regina':EXM,'cabbie':EXM,'stretch':EXM}
