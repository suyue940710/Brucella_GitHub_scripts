# -*- coding: utf-8 -*-

user_input = input("ResFinder_Output_folderPath: ")
from Bio import SeqIO
import os
import pandas as pd
path=user_input
out_name=path.split('/')[-2]
file_list=os.listdir(path)
ARG_db_temp=[]
ARG_db=[]

# print(        " ..................阿弥陀佛 永无Bug...................")
# print(        "                       _oo0oo_                      ")
# print(        "                      o8888888o                     ")
# print(        '                      88" . "88                     ')
# print(        "                      (| -_- |)                     ")
# print(        "                      0\\  =  /0                    ")
# print(        "                   ___/‘---’\\___                   ")
# print(        "                  .' \\|       |/ '.                ")
# print(        "                 / \\\\|||  :  |||// \\             ")
# print(        "                / _||||| -卍-|||||_ \\              ")
# print(        "               |   | \\\\\\  -  /// |   |           ")
# print(        "               | \\_|  ''\\---/''  |_/ |            ")
# print(        "               \\  .-\\__  '-'  ___/-. /            ")
# print(        "             ___'. .'  /--.--\\  '. .'___           ")
# print(        "         ."" ‘<  ‘.___\\_<|>_/___.’>’ "".           ")
# print(        "       | | :  ‘- \\‘.;‘\\ _ /’;.’/ - ’ : | |        ")
# print(        "         \\  \\ ‘_.   \\_ __\\ /__ _/   .-’ /  /    ")
# print(        "    =====‘-.____‘.___ \\_____/___.-’___.-’=====     ")
# print(        "                       ‘=---=’                      ")
# print(        "                                                    ")
# print(        "....................................................")


for i in file_list:
    file=pd.read_csv(path+i,sep='\t')
    gene=file['GENE'].to_list()
    for ii in gene:
        ARG_db_temp.append(ii)
for i in ARG_db_temp:
    temp=i.split('_')[0]
    ARG_db.append(temp)
ARG_db=list(set(ARG_db))
Matrix=[]
Strain_name=[]
for i in file_list:
    Strain_name.append(i)
    length=len(ARG_db)
    zero_list=[0]*length
    file=pd.read_csv(path+i,sep='\t')
    gene_temp=file['GENE'].to_list()
    gene=[]
    for item in gene_temp:
        temp=item.split('_')[0]
        gene.append(temp)
    for ii in gene:
        index_number=ARG_db.index(ii)
        zero_list[index_number]+=1
    Matrix.append(zero_list)

Matrix_out=pd.DataFrame(Matrix,index=Strain_name,columns=ARG_db)
Matrix_out.to_csv(out_name+'.csv')

print("Finished")
