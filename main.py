import os,re
f=os.listdir('/input')[0];open('/output/'+f[:-3]+'.out','w').write(str(sum(map(int,re.findall(rb'took=(\d{1,30})ms',open('/input/'+f,'rb').read())))))
