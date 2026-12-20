import os,re
f=os.listdir('/input')[0];open(f'/output/{f[:-3]}.out','w').write(f"{sum(map(int,re.findall(rb'took=(\d{1,30})ms',open('/input/'+f,'rb').read())))}\n")
