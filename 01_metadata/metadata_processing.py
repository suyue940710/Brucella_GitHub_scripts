user_input = input("请输入Biosample输出文件: ")
import pandas as pd
import os
import shutil

def process_file(input_file):
    with open(input_file, 'r') as file:
        lines = file.readlines()
    current_content = []
    file_count = 1
    for line in lines:
        if line.strip():
            current_content.append(line)
        elif current_content:
            folder_name = "temp"
            if not os.path.exists(folder_name):
                os.makedirs(folder_name)
            output_file = os.path.join(folder_name, f"output_{file_count}.txt")
            with open(output_file, 'w') as file:
                file.writelines(current_content)
            current_content = []
            file_count += 1
    if current_content:
        folder_name = "temp"
        if not os.path.exists(folder_name):
            os.makedirs(folder_name)
        output_file = os.path.join(folder_name, f"output_{file_count}.txt")
        with open(output_file, 'w') as file:
            file.writelines(current_content)

process_file(user_input)

db=[]
with open(user_input, 'r') as file:
    for line in file:
        line = line.strip()
        if line.startswith('/'):
            line=line.split('=')[0]
            line=line.replace('/','')
            db.append(line)
db=list(set(db))

current_directory = os.getcwd()
temp_folder_path = os.path.join(current_directory, 'temp')
temp_folder_path_list=os.listdir(temp_folder_path)
Biosample_id=[]
Matrix=[]
Organism=[]

for i in temp_folder_path_list:
    read_path=os.path.join(temp_folder_path, i)
    with open(read_path, 'r') as file:
        for line in file:
            line = line.strip()
            if line.startswith('Accession:'):
                line=line.split(':')[1]
                line=line.replace(' ','')
                line=line.replace('ID','')
                line=line.replace('\t','')
                Biosample_id.append(line)
            if line.startswith('Organism:'):
                line=line.replace('Organism: ','')
                Organism.append(line)


for i in temp_folder_path_list:
    read_path=os.path.join(temp_folder_path, i)
    length=len(db)
    zero_list=[0]*length
    with open(read_path, 'r') as file:
        for line in file:
            line = line.strip()
            if line.startswith('/'):
                line_value=line.split('=')[-1]
                line_value=line_value.replace('"', '')
                line_index=line.split('=')[0]
                line_index=line_index.replace('/','')
                index_number=db.index(line_index)
                zero_list[index_number]=line_value
    Matrix.append(zero_list)
Matrix_out=pd.DataFrame(Matrix,index=Biosample_id,columns=db)
Matrix_out['Origanism']=Organism
Matrix_out.to_csv('Processed_BioSample_matrix.csv')

current_directory = os.getcwd()
temp_folder_path = os.path.join(current_directory, 'temp')
if os.path.exists(temp_folder_path):
    shutil.rmtree(temp_folder_path)


