import hashlib, subprocess, re, sys, os
UA="Mozilla/5.0 (JenseitsLogoWall/1.0; github.com/mleng-gif/jenseits)"
def wm(proj, name):
    n=name.replace(' ','_'); h=hashlib.md5(n.encode()).hexdigest()
    return f'https://upload.wikimedia.org/wikipedia/{proj}/{h[0]}/{h[:2]}/{n}'
SRC = {
 'cbs-sports': wm('commons','CBS_Sports_(2021).svg'),
 'marvel': wm('commons','Marvel_Logo.svg'),
 't-mobile': wm('commons','T-Mobile_logo_2022.svg'),
 'pbs': wm('commons','PBS_logo_2019.svg'),
 'ny-jets': wm('en','New_York_Jets_logo.svg'),
 'belmont': wm('commons','Belmont_Stakes_logo.svg'),
 'tishman-speyer': wm('en','Tishman-Speyer-Logo.PNG'),
 'sc-johnson': wm('commons','SC_Johnson_2018.svg'),
 'unitedhealthcare': wm('en','UnitedHealthcare_(logo).svg'),
 'wgn': wm('commons','WGN-TV_News_(2017).svg'),
 'careerbuilder': wm('commons','CareerBuilder_logo_horizontal-desktop_BLACK_R.svg'),
 'beech-nut': wm('commons','New_BN_LOGO_9-13.jpg'),
 'sei': wm('commons','SEI_Investments.svg'),
 'infor': wm('commons','Infor_logo.svg'),
 'verneek': 'https://assets.tina.io/7f8d3203-6290-4396-a5f4-3d2838c3275e/logo-verneek-full.svg',
 'the-max': 'https://www.msarts.org/wp-content/uploads/2026/04/max-header-2026.png',
}
for k,u in SRC.items():
    ext=os.path.splitext(u)[1].lower()
    out=f'{k}{ext}'
    r=subprocess.run(['curl','-sL','-A',UA,'--max-time','30','-o',out,'-w','%{http_code} %{size_download}',u],capture_output=True,text=True)
    print(f'{k:18} {r.stdout}  {u}')
