import os

path = os.getcwd()
inputdir = os.path.join(path,'join')
for(root,dirs,files) in os.walk(inputdir,topdown=True):
    for file in files:
        fin = os.path.join(root,file)
        renamed=file.replace('exp','test')
        fout=os.path.join(root,renamed)

        #print(fout)
        os.rename(fin,fout)