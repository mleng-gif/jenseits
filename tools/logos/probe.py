import hashlib, subprocess, sys, json
UA="JenseitsLogoWall/1.0 (portfolio client wall; github.com/mleng-gif/jenseits)"
C = {
 'cbs-sports': ['CBS_Sports_logo.svg','CBS_Sports_logo_(2021).svg','CBS_Sports_2021.svg','CBS_Sports.svg','CBS_Sports_logo_2021.svg'],
 'pbs': ['PBS_logo.svg','PBS_logo_2019.svg','PBS_Logo.svg','PBS_logo_(2019).svg','PBS_2019_logo.svg'],
 'ny-jets': ['New_York_Jets_logo.svg','New_York_Jets_wordmark.svg','New_York_Jets_logo_2024.svg','New_York_Jets_2024_logo.svg'],
 'sc-johnson': ['SC_Johnson_logo.svg','S._C._Johnson_&_Son_logo.svg','SC_Johnson_Logo.svg','SCJohnson_logo.svg'],
 'unitedhealthcare': ['UnitedHealthcare_logo.svg','UnitedHealth_Group_logo.svg','United_Healthcare_logo.svg','UnitedHealthcare_Logo.svg'],
 'wgn': ['WGN-TV_logo.svg','WGN_logo.svg','WGN-TV_2013_logo.svg','WGN_9_logo.svg','WGN_America_logo.svg'],
 'careerbuilder': ['CareerBuilder_logo.svg','CareerBuilder_Logo.svg','Careerbuilder_logo.svg','CareerBuilder.svg'],
 'beech-nut': ['Beech-Nut_logo.svg','Beech-Nut_Logo.svg','Beechnut_logo.svg'],
 'sei': ['SEI_Investments_logo.svg','SEI_logo.svg','SEI_Investments_Company_logo.svg'],
 'infor': ['Infor_logo.svg','Infor_Logo.svg','Infor_logo_2014.svg','Infor.svg'],
 'tishman-speyer': ['Tishman_Speyer_logo.svg','Tishman_Speyer_Logo.svg','TishmanSpeyer_logo.svg'],
 'belmont': ['Belmont_Stakes_logo.svg','Belmont_Stakes_Logo.svg','Belmont_Stakes.svg'],
 'public': ['Public.com_logo.svg','Public_(company)_logo.svg','Public.com_Logo.svg','Public_logo.svg'],
 'kinky-boots': ['Kinky_Boots_logo.svg','Kinky_Boots_musical_logo.svg'],
 'marvel-ent': ['Marvel_Entertainment_logo.svg','Marvel_Logo.svg','Marvel_logo.svg','MarvelLogo.svg'],
 't-mobile': ['T-Mobile_logo.svg','T-Mobile_US_Logo_2022_RGB_Magenta_on_Transparent.svg','T-Mobile_logo_2022.svg','T-Mobile_US_logo.svg'],
 'google': ['Google_2015_logo.svg'],
}
found={}
for k, names in C.items():
    for n in names:
        h=hashlib.md5(n.encode()).hexdigest()
        hit=None
        for proj in ('commons','en'):
            url=f'https://upload.wikimedia.org/wikipedia/{proj}/{h[0]}/{h[:2]}/{n}'
            code=subprocess.run(['curl','-s','-o','/dev/null','-w','%{http_code}','-A',UA,'-I','--max-time','12',url],capture_output=True,text=True).stdout
            if code=='200': hit=url; break
        if hit: found.setdefault(k,[]).append(hit)
    print(k, found.get(k,'-'), flush=True)
json.dump(found,open('found.json','w'),indent=1)
