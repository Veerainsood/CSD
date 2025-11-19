import re

jumpTable={}
jumpTable['JGT']='001'
jumpTable['JEQ']='010'
jumpTable['JGE']='011'
jumpTable['JLT']='100'
jumpTable['JNE']='101'
jumpTable['JLE']='110'
jumpTable['JMP']='111'

#ADM
dstTable={}
dstTable['M']='001'
dstTable['D']='010'
dstTable['MD']='011'
dstTable['A']='100'
dstTable['AM']='101'
dstTable['AD']='110'
dstTable['AMD']='111'


symbolTable={}
symbolTable['0']='101010'
symbolTable['1']='111111'
symbolTable['-1']='111010'
symbolTable['D']='001100'
symbolTable['A']='110000'
symbolTable['M']='110000'
symbolTable['!D']='001101'
symbolTable['!A']='110001'
symbolTable['!M']='110001'
symbolTable['-D']='001111'
symbolTable['-A']='110011'
symbolTable['M+1']='110111'
symbolTable['D+1']='011111'
symbolTable['A+1']='110111'
symbolTable['D-1']='001110'
symbolTable['A-1']='110010'
symbolTable['M-1']='110010'
symbolTable['D+A']='000010'
symbolTable['A+D']='000010'
symbolTable['D+M']='000010'
symbolTable['M+D']='000010'
symbolTable['D-A']='010011'
symbolTable['D-M']='010011'
symbolTable['A-D']='000111'
symbolTable['A-M']='000111'
symbolTable['M-D']='000111'
symbolTable['D|M']='010101'
symbolTable['M|D']='010101'
symbolTable['D|A']='010101'
symbolTable['A|D']='010101'
symbolTable['D&A']='000000'
symbolTable['D&M']='000000'
symbolTable['A&D']='000000'
symbolTable['M&D']='000000'

table = {
         'SP':'0', 
         'LCL':'1', 
         'ARG':'2', 
         'THIS':'3', 
         'THAT':'4', 
         'SCREEN':'16384', 
         'KEYBOARD':'24576'
        }

reg = ['SP',
       'LCL',
       'ARG',
       'THIS',
       'THAT',
       'SCREEN',
       'KEYBOARD']

def convert(input):
    index=0
    new_lines=[]
    for line in input:
        if line[0]=='(':
            text = line[1:-1]
            table[text]=index
            input.remove(line)
        index += 1
    index = 0
    curr_mem = 16
    for line in input:
        if line[0]=='@':
            text = line[1:]
            if text=='R0' or text=='R1' or text=='R2' or text=='R3' or text=='R4' or text=='R5' or text=='R6' or text=='R7' or text=='R8' or text=='R9' or text=='R10' or text=='R11' or text=='R12' or text=='R13' or text=='R14' or text=='R15':
                num = text[1:]
                new_lines.append('@'+num)
            elif text in reg:
                num = table.get(text)
                new_lines.append('@'+num)
            elif text.isnumeric():
                new_lines.append(line)
            else:
                text=line[1:]
                num = table.get(text)
                if num is not None:
                    new_lines.append('@'+str(num))
                else:
                    new_lines.append('@'+str(curr_mem))
                    table[line[1:]] = curr_mem
                    curr_mem = curr_mem + 1     
        elif line[0]=='(':
            index += 1
            continue
        else:
            new_lines.append(line)    
        index += 1
    return new_lines           

def A_instr(line):
    binary_num = bin(int(line[1:]))
    num = binary_num[2:]
    print(num.zfill(16))
    f2.write(num.zfill(16))
    f2.write('\n')

def C_instr(line):
    index=line.find(';')
    final_text='111'
    if index==-1:
        index_eq = line.find('=')
        if index_eq==-1:
            print('Wrong instruction')
            print(line)
        else:
            try:
                dest = line[:index_eq]
                value = line[index_eq+1:]
                if value.find('M')!=-1:
                    final_text+='1' + symbolTable.get(value) + dstTable.get(dest) + '000'
                else:
                    final_text+='0' + symbolTable.get(value) + dstTable.get(dest) + '000'
            except:
                print('Wrong instruction')
                print(line)
    else:
        index_sc = line.find(';')
        value = line[:index_sc]
        jump_at = line[index_sc+1:]
        if value=='' or jump_at=='':
            print('Wrong instruction')
            print(line)
        else:
            try:
                if value.find('M')!=-1:
                    final_text+='1' + symbolTable.get(value) + '000' + jumpTable.get(jump_at)
                else:
                    final_text+='0' + symbolTable.get(value) + '000' + jumpTable.get(jump_at)
            except:
                print('Wrong instruction')
                print(line)
    print(final_text)
    f2.write(final_text)
    f2.write('\n')

def check_A_C_instr(new_lines):
    for line in new_lines:
        if line[0]=='@':
            A_instr(line)
        else:
            C_instr(line)

fname = "bubble_sort.asm"

f1 = open(fname, "r")
asm_lines = f1.readlines()

f2 = open(fname.replace('.asm','.hack'),"w+")

input=[]
for lines in asm_lines:
    new_line = ((lines.replace('\n','')).replace(' ','')).replace('\t','')
    new_line=re.sub('//.*','',str(new_line))
    if new_line!='': 
        input.append(new_line)

new_lines = convert(input)
check_A_C_instr(new_lines)
f1.close()
f2.close()
